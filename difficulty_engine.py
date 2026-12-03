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
