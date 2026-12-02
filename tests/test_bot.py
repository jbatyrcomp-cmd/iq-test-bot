from bot.certificate import generate_certificate_pdf
from bot.handlers.user import _pick_questions, _to_base36
from bot.i18n import format_duration, get_level_text, get_text
from bot.questions_seed import SEED_QUESTIONS
from bot.scoring import calculate_iq


def test_questions_500_unique():
    assert len(SEED_QUESTIONS) == 500
    assert len({q["text_en"] for q in SEED_QUESTIONS}) == 500
    assert len({q["text_uz"] for q in SEED_QUESTIONS}) == 500
    picked = _pick_questions(0x1234, 15)
    assert len(picked) == 15
    assert len({q["text_en"] for q in picked}) == 15


def test_stateless_token_encoding():
    ts = 1796199483
    b36 = _to_base36(ts)
    assert int(b36, 36) == ts
    sample_cb = f"q:u:ffff:14:15:45:{b36}:3"
    assert len(sample_cb.encode("utf-8")) <= 64


def test_scoring():
    high = calculate_iq(30.0, 30.0, 15, 15, 120)
    assert 135 <= high.iq_score <= 145
    assert high.level_key == "very_superior"
    assert high.accuracy_pct == 100

    low = calculate_iq(0.0, 30.0, 0, 15, 300)
    assert low.iq_score == 70
    assert low.level_key == "below_average"


def test_i18n_and_pdf():
    for lang, name in [("uz", "O'tkirbek Jo'rayev"), ("ru", "Алексей Петров"), ("en", "John Doe")]:
        assert get_text(lang, "btn_start_test")
        assert get_level_text(lang, "superior")
        pdf_bytes = generate_certificate_pdf(
            full_name=name,
            iq_score=128,
            level_key="superior",
            correct_count=13,
            total_count=15,
            duration_seconds=245,
            result_id=42,
            lang=lang,
        )
        assert pdf_bytes.startswith(b"%PDF-")
    assert format_duration(125) == "02:05"


if __name__ == "__main__":
    test_questions_500_unique()
    test_stateless_token_encoding()
    test_scoring()
    test_i18n_and_pdf()
    print("ALL STATELESS VERCEL TESTS PASSED!")
