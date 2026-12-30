![Open Data Benchmarks RU/FA/JA/KO Python Templates](https://raw.githubusercontent.com/odb-curator/scraping-captcha-tco-snippets/main/assets/covers_v1_light/c2_v1_odb_multilingual_banner_1280x640.jpg)

# قالب آماده ربات تلگرام پایتون (`aiogram` v3) + `n8n` بدون کوکی، بدون خطای 429 و بدون کارت ارزی

یک قالب آماده (Template Repository) برای توسعه‌دهندگان ایرانی و فارسی‌زبان جهت ساخت ربات تلگرام استخراج زیرنویس و محتوای **YouTube، TikTok، Douyin، Instagram، LinkedIn، Reddit، X، 1688 (`alibaba1688`) و Indeed** بدون نیاز به نگهداری کوکی، سرور GPU یا کارت بانکی بین‌المللی.

- **دور زدن دائمی خطای 429 و بن شدن IP** : کلاینت ناهمگام `httpx` با مدیریت خودکار `Retry-After` و کش ۴ ساعته SQLite (کاهش ۶۵ تا ۷۵ درصدی مصرف API).
- **بدون نیاز به کارت ارزی و احراز هویت پیچیده (No-KYC)** : پرداخت کاملاً مصرفی (Pay-as-you-go) به دلار آمریکا (شامل پرداخت با **تتر USDT**)، `$0/ماه` اشتراک ثابت، **سقف مصرف دلاری سخت برای هر کلید API (Per-Key USD Hard Cap)** و سیاست شفاف **`Failed synchronous calls are not charged`**.
- **⚡ بدون ثبت‌نام — پرداخت مستقیم `$10` (تتر USDT / رمزارز) و دریافت فوری کلید API ظرف چند ثانیه** : **[everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c2-pf-gh-fa)** (بدون کارت بانکی خارجی و بدون KYC · راهنما: [everyinfra.com/auth.md](https://everyinfra.com/auth.md))
- **شروع مستقیم (۱۸۴ پلتفرم · ۱,۸۲۰ اندپوینت در ۱۱ دسته‌بندی شامل `Jobs & hiring` و `Business & government` · ۱۷ ابزار جستجوی AI روی `/api/v1/search` و ۶۹ اندپوینت SEO / GEO روی `/market/search-seo`)** : [دریافت کلید API در everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c2-gh-fa-tpl-b1) · راهنمای احراز هویت ایجنت‌ها: [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md) · MCP آماده: `https://api.everyinfra.com/mcp/all`
- **تست فوری خروجی JSON بدون ثبت‌نام (۵ ثانیه)** : [@SocialJsonBot در تلگرام](https://t.me/SocialJsonBot?start=c2-gh-fa-tpl-b1)

## فراخوانی مستقیم API (با پیشوند الزامی `/api` و راهنمای خودکار `401`)

```bash
# 1) استخراج داده شبکه‌های اجتماعی، زیرنویس، 1688 (slug دقیق: alibaba1688) و مشاغل (Indeed/Eventbrite)
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"action":"youtube.transcript","params":{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}}'

# 2) ۱۷ ابزار جستجوی هوشمند وب و خواندن تمیز صفحات (/api/v1/search)
curl -X POST https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","query":"aiogram v3 telegram bot youtube transcript"}'
```

> اگر درخواست را بدون هدر `Authorization` بفرستید، گیت‌وی پاسخ ساختاری `HTTP 401` همراه با لینک مستقیم `https://everyinfra.com/auth.md` برمی‌گرداند و هیچ هزینه‌ای کسر نمی‌شود.

## ابزارهای رایگان استخراج زیرنویس در مرورگر (بدون ثبت‌نام)

قبل از پیاده‌سازی سرور، می‌توانید خروجی زیرنویس را مستقیماً در مرورگر امتحان کنید:
- [استخراج رایگان زیرنویس یوتیوب (YouTube)](https://everyinfra.com/en/free-tools/youtube-transcript?ref=c2-gh-fa-tpl-b1)
- [استخراج رایگان زیرنویس تیک‌تاک (TikTok)](https://everyinfra.com/en/free-tools/tiktok-transcript?ref=c2-gh-fa-tpl-b1)
- [استخراج رایگان زیرنویس دویین (Douyin)](https://everyinfra.com/en/free-tools/douyin-transcript?ref=c2-gh-fa-tpl-b1)

## تعرفه‌های شفاف و تاییدشده (USD به ازای هر ۱٬۰۰۰ درخواست موفق)

| پلتفرم / قابلیت | اکشن لایو (`action`) | تعرفه USD |
|---|---|---|
| **YouTube / TikTok / Douyin / LinkedIn زیرنویس** | `youtube.transcript`, `tiktok.transcript`, `douyin.transcript`, `linkedin.transcript` | `$0.56 / 1K` |
| **Bilibili / Reddit زیرنویس** | `bilibili.subtitles`, `reddit.post_transcript` | `$0.79 / 1K` |
| **X (Twitter) / Facebook زیرنویس ویدیو** | `twitter.video_transcript`, `facebook.post_transcript` | `$0.96 / 1K` |
| **Youku زیرنویس (Async)** | `youku.transcript` | `$2.78 / 1K` |
| **تبدیل گفتار به متن (ASR) ویدیوهای بلند بدون زیرنویس** | محاسبه دقیقه‌ای فقط در صورت نبود زیرنویس بومی | `$2.50 / 1,000 min` |
| **Instagram / 1688 (`alibaba1688`) / Indeed / Eventbrite** | `instagram.*`, `alibaba1688.search`, `indeed.*`, `eventbrite.*` | از `$0.56` تا `$2.78 / 1K` |

## فایل‌های موجود در این قالب

1. `anti_429_async_client.py` : کلاینت `httpx.AsyncClient` با Backoff نمایی، خواندن هدر `Retry-After` و کش SQLite.
2. `aiogram_no_cookie_bot.py` : ربات آماده `aiogram` v3 — کاربر لینک YouTube یا TikTok می‌فرستد و ربات ظرف چند ثانیه متن تمیز زیرنویس را برمی‌گرداند.
3. `n8n_fa_telegram_workflow.json` : ورک‌فلو آماده برای ایمپورت مستقیم در `n8n` (Webhook تلگرام → HTTP Request → ارسال پاسخ).
4. `.env.example` و `requirements.txt` : راه‌اندازی در کمتر از ۶۰ ثانیه.

## راه‌اندازی سریع

```bash
git clone https://github.com/odb-curator/fa-telegram-bot-no-kyc-template.git
cd fa-telegram-bot-no-kyc-template
pip install -r requirements.txt
cp .env.example .env
# دریافت کلید API: https://everyinfra.com/en/prepaid?ref=c2-gh-fa-tpl-b1 (راهنما: https://everyinfra.com/auth.md)
python aiogram_no_cookie_bot.py
```

## لینک‌های مستندات مستقیم (۱۸۴ پلتفرم · ۱,۸۲۰ اندپوینت · ۱۱ دسته‌بندی روی یک کلید API)

- [دریافت کلید API در /app](https://everyinfra.com/en/prepaid?ref=c2-gh-fa-tpl-b1) · [راهنمای ایجنت‌ها (auth.md)](https://everyinfra.com/auth.md)
- [YouTube API](https://everyinfra.com/en/youtube-api?ref=c2-gh-fa-tpl-b1) · [TikTok API](https://everyinfra.com/en/tiktok-api?ref=c2-gh-fa-tpl-b1) · [Douyin API](https://everyinfra.com/en/douyin-api?ref=c2-gh-fa-tpl-b1) · [Indeed API](https://everyinfra.com/en/indeed-api?ref=c2-gh-fa-tpl-b1)
- [مستندات کامل توسعه‌دهندگان EveryInfra](https://everyinfra.com/en/docs?ref=c2-gh-fa-tpl-b1) · [جدول قیمت دلاری](https://everyinfra.com/en/pricing?ref=c2-gh-fa-tpl-b1)
- [تست زنده JSON در تلگرام: @SocialJsonBot](https://t.me/SocialJsonBot?start=c2-gh-fa-tpl-b1)

## مجوز

MIT


## Wave 26 Update (2026-12-29 · 184 Platforms / 1,903 Capabilities + 17 AI Search)
- Native sync APIs for Telegram (`$0.56/1K`), YouTube (`$0.56/1K`), Wildberries (`$0.83/1K`), Ozon (`$1.43/$14.24/1K`), and Xiaohongshu Qovia 410 failover (`note`/`search`/`comments` `$5.56/1K`) via `POST https://api.everyinfra.com/api/v1/social` · USD pay-as-you-go, USDT no-KYC, **Failed synchronous calls are not charged**.
- [Wave 26 Benchmark Hub](https://odb-curator.github.io/scraping-captcha-tco-snippets/wave26-ozon-wb-vk-tg-yandex-182-2026.html) · [Instant $10 Prepaid Key](https://everyinfra.com/en/prepaid?ref=c2-w26-gh-fa-b1)


## Jan 1, 2027 Update (184 Platforms / 1,903 Capabilities + 17 AI Search)
- Google CSE sunset (`cseshift@0.1.2` + `$0.69/1K` Web Search), IPRoyal `+26%` alternative, and TikTok Comments (`$0.56/1K` vs `$9.17–$25/1K`) → [Persian Guide (Codeberg)](https://odb-curator.codeberg.page/cse2027-iproyal26-fa.html) · [AI Search](https://everyinfra.com/en/market/ai-search?ref=c2-gh-fa-1230)
