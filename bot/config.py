from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    webhook_secret: str
    questions_per_test: int


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    webhook_secret = os.getenv("WEBHOOK_SECRET", "").strip()
    questions_per_test = int(os.getenv("QUESTIONS_PER_TEST", "15"))
    return Config(
        bot_token=token,
        webhook_secret=webhook_secret,
        questions_per_test=questions_per_test,
    )
