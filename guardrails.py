import math


ALLOWED_PERFORMANCE_FIELDS = {
    "total_games",
    "recent_games",
    "recent_wins",
    "recent_losses",
    "recent_win_rate",
    "average_attempts",
    "average_score",
    "streak_status",
    "streak_count",
    "difficulty",
    "minimum_number",
    "maximum_number",
    "attempt_limit"
}


def sanitize_performance(performance_summary):

    if not isinstance(performance_summary, dict):
        return {}

    safe_summary = {}

    for field, value in performance_summary.items():

        if field not in ALLOWED_PERFORMANCE_FIELDS:
            continue

        if field == "difficulty":

            if value in (
                    "Beginner", "Easy", "Normal",
                    "Hard", "Expert"
            ):
                safe_summary[field] = value

        elif field == "streak_status":

            if value in ("won", "lost", None):
                safe_summary[field] = value

        elif type(value) in (int, float):

            if not math.isfinite(value):
                continue

            if field == "recent_win_rate":

                if 0 <= value <= 100:
                    safe_summary[field] = value

            elif field == "average_score":
                safe_summary[field] = value

            elif value >= 0:
                safe_summary[field] = value

    return safe_summary
