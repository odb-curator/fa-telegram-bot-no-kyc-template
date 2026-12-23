#!/usr/bin/env python3
"""Async httpx client with Retry-After backoff and 4-hour SQLite cache."""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import random
import sqlite3
import time
from pathlib import Path
from typing import Any

import httpx

GATEWAY_URL = "https://api.everyinfra.com/api/v1/social/execute"


class AsyncAnti429Client:
    def __init__(
        self,
        api_key: str | None = None,
        cache_db: str = ".fa_bot_cache.sqlite3",
        ttl_sec: int = 14_400,
    ) -> None:
        self.api_key = api_key or os.environ.get("EVERYINFRA_API_KEY", "").strip()
        if not self.api_key:
            raise RuntimeError("EVERYINFRA_API_KEY is missing in environment.")
        self.ttl_sec = ttl_sec
        self.db_path = Path(cache_db)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS api_cache (
                    k TEXT PRIMARY KEY,
                    v TEXT NOT NULL,
                    exp REAL NOT NULL
                )"""
            )
        self.http = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0, connect=10.0),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
        )

    @staticmethod
    def _key(action: str, params: dict[str, Any]) -> str:
        raw = json.dumps({"action": action, "params": params}, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    async def execute(self, action: str, params: dict[str, Any], max_retries: int = 3) -> dict[str, Any]:
        ckey = self._key(action, params)
        now = time.time()
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("SELECT v, exp FROM api_cache WHERE k = ?", (ckey,)).fetchone()
            if row and row[1] > now:
                return json.loads(row[0])

        last_err: Exception | None = None
        for attempt in range(max_retries):
            try:
                res = await self.http.post(GATEWAY_URL, json={"action": action, "params": params})
                if res.status_code == 200:
                    data = res.json()
                    with sqlite3.connect(self.db_path) as conn:
                        conn.execute(
                            "INSERT OR REPLACE INTO api_cache(k, v, exp) VALUES (?, ?, ?)",
                            (ckey, json.dumps(data, ensure_ascii=False), time.time() + self.ttl_sec),
                        )
                    return data
                if res.status_code in (429, 502, 503, 504):
                    ra = res.headers.get("Retry-After")
                    wait = float(ra) if ra and ra.isdigit() else (1.5 * (2**attempt) + random.uniform(0.1, 0.8))
                    await asyncio.sleep(min(wait, 20.0))
                    continue
                res.raise_for_status()
            except Exception as exc:
                last_err = exc
                await asyncio.sleep(1.5 * (2**attempt))
        raise RuntimeError(f"Action {action} failed after {max_retries} retries: {last_err}")

    async def close(self) -> None:
        await self.http.aclose()
