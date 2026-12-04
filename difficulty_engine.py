from logic_utils import (
    get_range_for_difficulty,
    get_attempt_limit
)

from performance import (
    analyze_recent_performance,
    get_current_streak,
    is_adaptive_ready
)

DIFFICULTY_LEVELS = [
    "Beginner",
    "Easy",
    "Normal",
    "Hard",
    "Expert"
]


def recommend_difficulty(game_history, current_difficulty):

    if current_difficulty not in DIFFICULTY_LEVELS:
        return "Normal"

    if not is_adaptive_ready(game_history):
        return current_difficulty

    current_index = DIFFICULTY_LEVELS.index(
        current_difficulty
    )

    level_history = []

    for game in reversed(game_history):
        if game["difficulty"] != current_difficulty:
            break

        level_history.insert(0, game)

    recent = analyze_recent_performance(level_history)
    streak = get_current_streak(level_history)

    win_rate = recent["win_rate"]
    total_games = recent["total_games"]

    increase = (
                       streak["status"] == "won"
                       and streak["count"] >= 3
               ) or (
                       total_games >= 5 and win_rate >= 80
               )

    decrease = (
                       streak["status"] == "lost"
                       and streak["count"] >= 3
               ) or (
                       total_games >= 5 and win_rate <= 20
               )

    if increase and not decrease:
        next_index = min(
            current_index + 1,
            len(DIFFICULTY_LEVELS) - 1
        )

    elif decrease and not increase:
        next_index = max(current_index - 1, 0)

    else:
        next_index = current_index

    return DIFFICULTY_LEVELS[next_index]

def get_dynamic_settings(difficulty, adjustment=0):

    low, high = get_range_for_difficulty(difficulty)
    attempt_limit = get_attempt_limit(difficulty)

    adjustment = max(0, adjustment)

    if difficulty == "Beginner":
        attempt_limit += adjustment

    elif difficulty == "Expert":
        high += adjustment * 250

    return {
        "difficulty": difficulty,
        "low": low,
        "high": high,
        "attempt_limit": attempt_limit,
        "adjustment": adjustment
    }

def recommend_dynamic_settings(
        game_history,
        current_difficulty,
        current_adjustment=0
):
    if not is_adaptive_ready(game_history):
        return get_dynamic_settings(
            current_difficulty,
            current_adjustment
        )

    matching_games = []

    for game in reversed(game_history):
        if (
                game["difficulty"] != current_difficulty
                or game.get("adjustment", 0) != current_adjustment
        ):
            break

        matching_games.insert(0, game)

    recent = analyze_recent_performance(matching_games)
    streak = get_current_streak(matching_games)

    increase = (
                       streak["status"] == "won"
                       and streak["count"] >= 3
               ) or (
                       recent["total_games"] >= 5
                       and recent["win_rate"] >= 80
               )

    decrease = (
                       streak["status"] == "lost"
                       and streak["count"] >= 3
               ) or (
                       recent["total_games"] >= 5
                       and recent["win_rate"] <= 20
               )

    index = DIFFICULTY_LEVELS.index(current_difficulty)

    if increase and not decrease:

        if current_difficulty == "Expert":
            current_adjustment += 1

        elif current_difficulty == "Beginner" and current_adjustment > 0:
            current_adjustment -= 1

        else:
            current_difficulty = DIFFICULTY_LEVELS[index + 1]
            current_adjustment = 0

    elif decrease and not increase:

        if current_difficulty == "Beginner":
            current_adjustment += 1

        elif current_difficulty == "Expert" and current_adjustment > 0:
            current_adjustment -= 1

        else:
            current_difficulty = DIFFICULTY_LEVELS[index - 1]
            current_adjustment = 0

    return get_dynamic_settings(
        current_difficulty,
        current_adjustment
    )
