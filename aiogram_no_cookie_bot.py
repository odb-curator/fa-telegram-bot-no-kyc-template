#!/usr/bin/env python3
"""Minimal aiogram v3 Telegram bot for cookie-free YouTube/TikTok/Douyin transcripts ($0.56/1K)."""
from __future__ import annotations

import asyncio
import os
import re

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from anti_429_async_client import AsyncAnti429Client

URL_RE = re.compile(r"https?://\S+")


def detect_action(url: str) -> str | None:
    low = url.lower()
    if "youtube.com" in low or "youtu.be" in low:
        return "youtube.transcript"
    if "tiktok.com" in low:
        return "tiktok.transcript"
    if "douyin.com" in low:
        return "douyin.transcript"
    if "linkedin.com" in low:
        return "linkedin.transcript"
    if "reddit.com" in low:
        return "reddit.post_transcript"
    return None


async def main() -> None:
    bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
    bot = Bot(token=bot_token)
    dp = Dispatcher()
    client = AsyncAnti429Client()

    @dp.message(CommandStart())
    async def on_start(msg: Message) -> None:
        await msg.answer(
            "سلام! لینک ویدیو YouTube، TikTok، Douyin یا LinkedIn را بفرستید تا زیرنویس آن بدون نیاز به کوکی استخراج شود."
        )

    @dp.message(F.text)
    async def on_link(msg: Message) -> None:
        m = URL_RE.search(msg.text or "")
        if not m:
            await msg.answer("لطفاً یک لینک معتبر YouTube / TikTok / Douyin ارسال کنید.")
            return
        url = m.group(0)
        action = detect_action(url)
        if not action:
            await msg.answer("این دامنه در این نمونه پشتیبانی نشده است (YouTube / TikTok / Douyin / LinkedIn / Reddit).")
            return

        status_msg = await msg.answer(f"در حال دریافت از `{action}` ...")
        try:
            resp = await client.execute(action, {"url": url})
            segs = resp.get("data", {}).get("segments") or []
            text = " ".join(s.get("text", "") for s in segs).strip()
            if not text:
                await status_msg.edit_text("زیرنویس آماده یافت نشد؛ برای ویدیوهای بدون زیرنویس می‌توانید مسیر ASR دقیقه‌ای را فعال کنید.")
                return
            await status_msg.edit_text(text[:3800])
        except Exception as exc:
            await status_msg.edit_text(f"خطا در دریافت داده: {exc}")

    try:
        await dp.start_polling(bot)
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
