import asyncio
from http.server import BaseHTTPRequestHandler
import json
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
    bot, _ = create_bot_and_dispatcher(config)
    try:
        ok = await bot.set_webhook(
            url=webhook_url,
            secret_token=secret or None,
            drop_pending_updates=True,
        )
        return {"ok": ok, "webhook_url": webhook_url}
    finally:
        await bot.session.close()


class handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        config = load_config()

        if params.get("setup") == ["1"]:
            host = self.headers.get("Host", "")
            proto = self.headers.get("X-Forwarded-Proto", "https")
            webhook_url = f"{proto}://{host}/api/webhook"
            res = asyncio.run(_setup_webhook(webhook_url, config.webhook_secret))
            body = json.dumps(res).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"status":"ok","service":"iq-test-bot-webhook"}')

    def do_POST(self) -> None:
        config = load_config()
        if config.webhook_secret:
            req_secret = self.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
            if req_secret != config.webhook_secret:
                self.send_response(403)
                self.end_headers()
                self.wfile.write(b"Forbidden")
                return

        length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(length)
        payload = json.loads(raw_body.decode("utf-8"))

        asyncio.run(_process_update(payload))

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')
