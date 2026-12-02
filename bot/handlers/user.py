import html
import random
import time

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import BufferedInputFile, CallbackQuery, Message

from bot.certificate import generate_certificate_pdf
from bot.config import Config
from bot.i18n import TEXTS, format_duration, get_level_text, get_text
from bot.keyboards import (
    language_inline_keyboard,
    question_inline_keyboard,
    welcome_inline_keyboard,
)
from bot.questions_seed import SEED_QUESTIONS
from bot.scoring import calculate_iq

router = Router()

_LANG_TO_CODE = {"uz": "u", "ru": "r", "en": "e"}
_CODE_TO_LANG = {"u": "uz", "r": "ru", "e": "en"}


def _to_base36(n: int) -> str:
    chars = "0123456789abcdefghijklmnopqrstuvwxyz"
    if n <= 0:
        return "0"
    out: list[str] = []
    while n:
        n, r = divmod(n, 36)
        out.append(chars[r])
    return "".join(reversed(out))


def _pick_questions(seed: int, total: int) -> list[dict]:
    count = min(total, len(SEED_QUESTIONS))
    indices = random.Random(seed).sample(range(len(SEED_QUESTIONS)), count)
    return [SEED_QUESTIONS[i] for i in indices]


async def _send_question(
    target: Message,
    questions: list[dict],
    step: int,
    lang: str,
    seed_hex: str,
    correct: int,
    w_earned: int,
    start_b36: str,
    edit: bool = False,
) -> None:
    q = questions[step]
    q_text = q.get(f"text_{lang}") or q["text_uz"]
    options = q.get(f"options_{lang}") or q["options_uz"]

    body = get_text(lang, "question_header").format(
        current=step + 1,
        total=len(questions),
        text=html.escape(q_text),
    )
    markup = question_inline_keyboard(
        options=options,
        lang_code=_LANG_TO_CODE.get(lang, "u"),
        seed_hex=seed_hex,
        step=step,
        correct=correct,
        w_earned=w_earned,
        start_b36=start_b36,
    )
    if edit:
        await target.edit_text(body, reply_markup=markup)
    else:
        await target.answer(body, reply_markup=markup)


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        get_text("uz", "choose_lang"),
        reply_markup=language_inline_keyboard(),
    )


@router.callback_query(F.data == "choose_lang")
async def cb_choose_lang(callback: CallbackQuery) -> None:
    await callback.answer()
    if callback.message:
        await callback.message.edit_text(
            get_text("uz", "choose_lang"),
            reply_markup=language_inline_keyboard(),
        )


@router.callback_query(F.data.startswith("lang:"))
async def cb_set_language(callback: CallbackQuery, config: Config) -> None:
    lang = callback.data.split(":", 1)[1]
    if lang not in TEXTS:
        lang = "uz"
    await callback.answer(get_text(lang, "lang_saved"))
    if callback.message:
        await callback.message.edit_text(
            get_text(lang, "welcome").format(
                name=html.escape(callback.from_user.full_name),
                count=config.questions_per_test,
            ),
            reply_markup=welcome_inline_keyboard(lang),
        )


@router.message(Command("test"))
async def cmd_test(message: Message, config: Config) -> None:
    seed = random.SystemRandom().randint(0, 0xFFFF)
    seed_hex = f"{seed:04x}"
    start_b36 = _to_base36(int(time.time()))
    questions = _pick_questions(seed, config.questions_per_test)
    await _send_question(
        target=message,
        questions=questions,
        step=0,
        lang="uz",
        seed_hex=seed_hex,
        correct=0,
        w_earned=0,
        start_b36=start_b36,
        edit=False,
    )


@router.callback_query(F.data.startswith("start:"))
async def cb_start_test(callback: CallbackQuery, config: Config) -> None:
    lang = callback.data.split(":", 1)[1]
    if lang not in TEXTS:
        lang = "uz"
    seed = random.SystemRandom().randint(0, 0xFFFF)
    seed_hex = f"{seed:04x}"
    start_b36 = _to_base36(int(time.time()))
    questions = _pick_questions(seed, config.questions_per_test)
    await callback.answer()
    if callback.message:
        await _send_question(
            target=callback.message,
            questions=questions,
            step=0,
            lang=lang,
            seed_hex=seed_hex,
            correct=0,
            w_earned=0,
            start_b36=start_b36,
            edit=True,
        )


@router.callback_query(F.data.startswith("cancel:"))
async def cb_cancel_test(callback: CallbackQuery) -> None:
    code = callback.data.split(":", 1)[1]
    lang = _CODE_TO_LANG.get(code, "uz")
    await callback.answer()
    if callback.message:
        await callback.message.edit_text(
            get_text(lang, "test_cancelled"),
            reply_markup=welcome_inline_keyboard(lang),
        )


@router.callback_query(F.data.startswith("q:"))
async def cb_answer(callback: CallbackQuery, config: Config) -> None:
    parts = callback.data.split(":")
    if len(parts) != 8:
        await callback.answer()
        return

    _, lang_code, seed_hex, step_s, correct_s, w_earned_s, start_b36, chosen_s = parts
    lang = _CODE_TO_LANG.get(lang_code, "uz")
    seed = int(seed_hex, 16)
    step = int(step_s)
    correct = int(correct_s)
    w_earned = int(w_earned_s)
    chosen = int(chosen_s)
    started_at = int(start_b36, 36)

    questions = _pick_questions(seed, config.questions_per_test)
    if step >= len(questions):
        await callback.answer()
        return

    q = questions[step]
    if chosen == q["correct_index"]:
        correct += 1
        w_earned += int(q["difficulty"])

    next_step = step + 1
    await callback.answer()

    if next_step < len(questions):
        if callback.message:
            await _send_question(
                target=callback.message,
                questions=questions,
                step=next_step,
                lang=lang,
                seed_hex=seed_hex,
                correct=correct,
                w_earned=w_earned,
                start_b36=start_b36,
                edit=True,
            )
        return

    # Test completed
    duration_seconds = max(1, int(time.time()) - started_at)
    weighted_max = sum(float(item["difficulty"]) for item in questions)
    evaluation = calculate_iq(
        weighted_earned=float(w_earned),
        weighted_max=weighted_max,
        correct_count=correct,
        total_count=len(questions),
        duration_seconds=duration_seconds,
    )

    user = callback.from_user
    level_text = get_level_text(lang, evaluation.level_key)
    summary = get_text(lang, "test_finished").format(
        iq=evaluation.iq_score,
        level=html.escape(level_text),
        correct=correct,
        total=len(questions),
        pct=evaluation.accuracy_pct,
        duration=format_duration(duration_seconds),
    )

    if callback.message:
        await callback.message.edit_text(
            summary,
            reply_markup=welcome_inline_keyboard(lang),
        )
        pdf_bytes = generate_certificate_pdf(
            full_name=user.full_name,
            iq_score=evaluation.iq_score,
            level_key=evaluation.level_key,
            correct_count=correct,
            total_count=len(questions),
            duration_seconds=duration_seconds,
            result_id=seed,
            lang=lang,
        )
        doc = BufferedInputFile(pdf_bytes, filename=f"IQ_Certificate_{seed_hex.upper()}.pdf")
        await callback.message.answer_document(
            document=doc,
            caption=get_text(lang, "cert_caption").format(name=html.escape(user.full_name)),
        )
