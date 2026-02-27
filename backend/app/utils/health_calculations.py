from typing import Optional


def calculate_trend(values: list[float]) -> tuple[str, float]:
    """Calculate trend direction and percentage change from a list of values."""
    if len(values) < 2:
        return "stable", 0.0

    first_half = values[: len(values) // 2]
    second_half = values[len(values) // 2 :]

    avg_first = sum(first_half) / len(first_half)
    avg_second = sum(second_half) / len(second_half)

    if avg_first == 0:
        return "stable", 0.0

    change_percent = ((avg_second - avg_first) / avg_first) * 100

    if change_percent > 5:
        return "increasing", round(change_percent, 1)
    elif change_percent < -5:
        return "decreasing", round(change_percent, 1)
    return "stable", round(change_percent, 1)


def calculate_health_score(
    sleep_score: Optional[float] = None,
    stress_score: Optional[float] = None,
    heart_score: Optional[float] = None,
    activity_score: Optional[float] = None,
) -> float:
    """Calculate overall health score from component scores (0-100)."""
    scores = []
    weights = []

    if sleep_score is not None:
        scores.append(sleep_score)
        weights.append(0.30)  # Sleep: 30%
    if stress_score is not None:
        # Invert stress (lower stress = better score)
        scores.append(100 - stress_score)
        weights.append(0.25)  # Stress: 25%
    if heart_score is not None:
        scores.append(heart_score)
        weights.append(0.20)  # Heart: 20%
    if activity_score is not None:
        scores.append(activity_score)
        weights.append(0.25)  # Activity: 25%

    if not scores:
        return 50.0

    total_weight = sum(weights)
    weighted_sum = sum(s * w for s, w in zip(scores, weights))
    return round(weighted_sum / total_weight, 1)
