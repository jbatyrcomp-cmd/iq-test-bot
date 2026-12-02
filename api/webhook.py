import asyncio
from http.server import BaseHTTPRequestHandler
import json
import traceback
from urllib.parse import parse_qs, urlparse

from aiogram.types import Update

from bot.app import create_bot_and_dispatcher
from bot.config import load_config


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

            res = asyncio.run(_get_webhook_status())
            self._send_json(200, res)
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
