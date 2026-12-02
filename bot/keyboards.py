from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from bot.i18n import get_text


def language_inline_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang:uz"),
                InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru"),
                InlineKeyboardButton(text="🇬🇧 English", callback_data="lang:en"),
            ]
        ]
    )


def welcome_inline_keyboard(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=get_text(lang, "btn_start_test"),
                    callback_data=f"start:{lang}",
                )
            ],
            [
                InlineKeyboardButton(
                    text=get_text(lang, "btn_language"),
                    callback_data="choose_lang",
                )
            ],
        ]
    )


def question_inline_keyboard(
    options: list[str],
    lang_code: str,
    seed_hex: str,
    step: int,
    correct: int,
    w_earned: int,
    start_b36: str,
) -> InlineKeyboardMarkup:
    labels = ["A", "B", "C", "D"]
    rows = []
    for idx, opt in enumerate(options):
        prefix = labels[idx] if idx < len(labels) else str(idx + 1)
        cb = f"q:{lang_code}:{seed_hex}:{step}:{correct}:{w_earned}:{start_b36}:{idx}"
        rows.append([InlineKeyboardButton(text=f"{prefix}) {opt}", callback_data=cb)])
    rows.append(
        [
            InlineKeyboardButton(
                text=get_text(lang_code if len(lang_code) == 2 else {"u": "uz", "r": "ru", "e": "en"}[lang_code], "btn_cancel"),
                callback_data=f"cancel:{lang_code}",
            )
        ]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)
