from dataclasses import dataclass


@dataclass(frozen=True)
class IQEvaluation:
    iq_score: int
    level_key: str
    accuracy_pct: int


def calculate_iq(
    weighted_earned: float,
    weighted_max: float,
    correct_count: int,
    total_count: int,
    duration_seconds: int,
) -> IQEvaluation:
    """Compute an IQ score on a ~70-145 scale using weighted accuracy and a modest speed bonus."""
    if total_count <= 0 or weighted_max <= 0:
        return IQEvaluation(iq_score=70, level_key="below_average", accuracy_pct=0)

    ratio = max(0.0, min(1.0, weighted_earned / weighted_max))
    accuracy_pct = round((correct_count / total_count) * 100)

    # Base IQ ranges from 70 (0%) to 135 (100%)
    base_iq = 70.0 + ratio * 65.0

    # Modest speed bonus (up to +10) only if accuracy >= 60% and average < 25s/question
    avg_sec = duration_seconds / total_count
    speed_bonus = 0.0
    if ratio >= 0.6 and avg_sec < 25.0:
        speed_bonus = min(10.0, (25.0 - avg_sec) * 0.5 * ratio)

    iq_score = max(70, min(145, round(base_iq + speed_bonus)))

    if iq_score >= 130:
        level_key = "very_superior"
    elif iq_score >= 120:
        level_key = "superior"
    elif iq_score >= 110:
        level_key = "high_average"
    elif iq_score >= 90:
        level_key = "average"
    elif iq_score >= 80:
        level_key = "low_average"
    else:
        level_key = "below_average"

    return IQEvaluation(
        iq_score=iq_score,
        level_key=level_key,
        accuracy_pct=accuracy_pct,
    )
