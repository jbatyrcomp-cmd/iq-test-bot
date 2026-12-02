import asyncio
import logging

from bot.app import create_bot_and_dispatcher
from bot.config import load_config


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    config = load_config()
    if not config.bot_token:
        raise RuntimeError(
            "BOT_TOKEN topilmadi! .env faylini yarating va BOT_TOKEN ni kiriting."
        )

    bot, dp = create_bot_and_dispatcher(config)
    await bot.delete_webhook(drop_pending_updates=True)
    logging.info("IQ Test Bot ishga tushdi!")
    await dp.start_polling(bot, config=config)


if __name__ == "__main__":
    asyncio.run(main())
