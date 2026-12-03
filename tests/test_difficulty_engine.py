from difficulty_engine import recommend_difficulty
from performance import record_game


def create_history(difficulty, results):
    history = []

    for status in results:
        record_game(history, difficulty, 4, status, 50)

    return history


def test_not_enough_games():
    history = create_history("Easy", ["won"] * 4)

    assert recommend_difficulty(history, "Easy") == "Easy"


def test_increase_difficulty():
    history = create_history("Easy", ["won"] * 5)

    assert recommend_difficulty(history, "Easy") == "Normal"


def test_decrease_difficulty():
    history = create_history("Easy", ["lost"] * 5)

    assert recommend_difficulty(history, "Easy") == "Beginner"


def test_maintain_difficulty():
    history = create_history(
        "Normal",
        ["won", "lost", "won", "lost", "won"]
    )

    assert recommend_difficulty(history, "Normal") == "Normal"


def test_beginner_boundary():
    history = create_history("Beginner", ["lost"] * 5)

    assert recommend_difficulty(history, "Beginner") == "Beginner"


def test_expert_boundary():
    history = create_history("Expert", ["won"] * 5)

    assert recommend_difficulty(history, "Expert") == "Expert"


def test_high_win_rate():
    history = create_history(
        "Normal",
        ["won", "won", "lost", "won", "won"]
    )

    assert recommend_difficulty(history, "Normal") == "Hard"


def test_low_win_rate():
    history = create_history(
        "Hard",
        ["lost", "lost", "won", "lost", "lost"]
    )

    assert recommend_difficulty(history, "Hard") == "Normal"


def test_continuous_adaptation():
    history = create_history("Normal", ["won"] * 5)

    assert recommend_difficulty(history, "Normal") == "Hard"

    for i in range(5):
        record_game(history, "Normal", 8, "lost", -40)

    assert recommend_difficulty(history, "Normal") == "Easy"


def test_difficulty_change():
    history = create_history("Easy", ["won"] * 5)

    record_game(history, "Normal", 4, "won", 50)

    assert recommend_difficulty(history, "Normal") == "Normal"


def test_invalid_difficulty():
    assert recommend_difficulty([], "Unknown") == "Normal"


def test_winning_streak():
    history = create_history(
        "Normal",
        ["lost", "lost", "won", "won", "won"]
    )

    assert recommend_difficulty(history, "Normal") == "Hard"


def test_losing_streak():
    history = create_history(
        "Normal",
        ["won", "won", "lost", "lost", "lost"]
    )

    assert recommend_difficulty(history, "Normal") == "Easy"
