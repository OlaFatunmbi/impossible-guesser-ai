import json
from pathlib import Path


KNOWLEDGE_BASE_PATH = (
        Path(__file__).resolve().parent
        / "knowledge_base"
        / "strategies.json"
)


def load_strategies():
    with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def identify_player_patterns(performance_summary):

    patterns = []

    win_rate = performance_summary.get("recent_win_rate", 0)
    average_attempts = performance_summary.get("average_attempts", 0)
    average_score = performance_summary.get("average_score", 0)
    streak_status = performance_summary.get("streak_status")
    streak_count = performance_summary.get("streak_count", 0)
    attempt_limit = performance_summary.get("attempt_limit", 8)

    if win_rate <= 40:
        patterns.append("low_win_rate")

    elif win_rate >= 80:
        patterns.append("high_win_rate")

    else:
        patterns.append("balanced_performance")

    if average_attempts >= attempt_limit * 0.75:
        patterns.append("high_attempts")

    if average_score <= 0:
        patterns.append("low_score")

    if streak_status == "won" and streak_count >= 3:
        patterns.append("winning_streak")

    if streak_status == "lost" and streak_count >= 3:
        patterns.append("losing_streak")

    return patterns


def retrieve_strategies(performance_summary, top_k=3):

    strategies = load_strategies()
    patterns = identify_player_patterns(performance_summary)

    ranked_strategies = []

    for strategy in strategies:

        relevance_score = len(
            set(strategy["tags"]) & set(patterns)
        )

        if relevance_score > 0:
            ranked_strategies.append(
                (relevance_score, strategy)
            )

    ranked_strategies.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        strategy
        for score, strategy in ranked_strategies[:top_k]
    ]
