import asyncio
from http.server import BaseHTTPRequestHandler
import json
import traceback
from urllib.parse import parse_qs, urlparse

from aiogram.types import Update

from bot.app import create_bot_and_dispatcher
from bot.config import load_config
from bot.questions_seed import SEED_QUESTIONS


async def _process_update(payload: dict) -> None:
    config = load_config()
    bot, dp = create_bot_and_dispatcher(config)
    try:
        update = Update.model_validate(payload, context={"bot": bot})
        await dp.feed_update(bot, update, config=config)
    finally:
        await bot.session.close()


async def _setup_webhook(webhook_url: str, secret: str) -> dict:
    config = load_config()
    if not config.bot_token:
        return {
            "ok": False,
            "error": "BOT_TOKEN topilmadi! Vercel Settings -> Environment Variables ga BOT_TOKEN qo'shing va Redeploy qiling.",
        }
    bot, _ = create_bot_and_dispatcher(config)
    try:
        ok = await bot.set_webhook(
            url=webhook_url,
            secret_token=secret or None,
            drop_pending_updates=True,
        )
        info = await bot.get_webhook_info()
        return {
            "ok": ok,
            "webhook_url": info.url,
            "pending_update_count": info.pending_update_count,
            "last_error_message": info.last_error_message,
        }
    finally:
        await bot.session.close()


async def _get_webhook_status() -> dict:
    config = load_config()
    if not config.bot_token:
        return {
            "ok": False,
            "error": "BOT_TOKEN topilmadi! Vercel Settings -> Environment Variables ga BOT_TOKEN qo'shing va Redeploy qiling.",
        }
    bot, _ = create_bot_and_dispatcher(config)
    try:
        me = await bot.get_me()
        info = await bot.get_webhook_info()
        return {
            "ok": True,
            "bot_username": f"@{me.username}",
            "webhook_url": info.url,
            "pending_update_count": info.pending_update_count,
            "last_error_message": info.last_error_message,
        }
    finally:
        await bot.session.close()


def _render_status_html() -> bytes:
    return f"""<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IQ Test Bot — Vercel</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #f8fafc;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0;
      padding: 24px;
    }}
    .card {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 16px;
      padding: 32px;
      max-width: 480px;
      text-align: center;
    }}
    h1 {{ margin: 0 0 12px; font-size: 1.8rem; }}
    p {{ color: #cbd5e1; line-height: 1.6; }}
    .badge {{
      display: inline-block;
      margin-top: 16px;
      background: #fbbf24;
      color: #0f172a;
      font-weight: 700;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>🧠 IQ Test Telegram Bot</h1>
    <p>Bot Vercel serverless muhitida muvaffaqiyatli ishlamoqda.</p>
    <p>O'zbek, Rus va Ingliz tillarida {len(SEED_QUESTIONS)} ta noyob savol va PDF sertifikat.</p>
    <div class="badge">Status: Online ✅</div>
    <p style="margin-top:20px;">
      <a href="/api/webhook?setup=1" style="color:#93c5fd;font-weight:600;text-decoration:none;">
        🔗 Webhook'ni ulash / tekshirish →
      </a>
    </p>
  </div>
</body>
</html>""".encode("utf-8")


class handler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        try:
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)
            config = load_config()

            if params.get("setup") == ["1"]:
                host = self.headers.get("Host", "")
                proto = self.headers.get("X-Forwarded-Proto", "https")
                webhook_url = f"{proto}://{host}/api/webhook"
                res = asyncio.run(_setup_webhook(webhook_url, config.webhook_secret))
                self._send_json(200, res)
                return

            if parsed.path.startswith("/api/webhook"):
                res = asyncio.run(_get_webhook_status())
                self._send_json(200, res)
                return

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(_render_status_html())
        except Exception as exc:
            traceback.print_exc()
            self._send_json(500, {"ok": False, "error": str(exc)})

    def do_POST(self) -> None:
        try:
            config = load_config()
            if config.webhook_secret:
                req_secret = self.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
                if req_secret != config.webhook_secret:
                    self._send_json(403, {"ok": False, "error": "Invalid secret token"})
                    return

            length = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(length)
            payload = json.loads(raw_body.decode("utf-8"))

            asyncio.run(_process_update(payload))
            self._send_json(200, {"ok": True})
        except Exception as exc:
            traceback.print_exc()
            self._send_json(500, {"ok": False, "error": str(exc)})
