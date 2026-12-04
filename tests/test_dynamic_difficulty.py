from difficulty_engine import (
    get_dynamic_settings,
    recommend_dynamic_settings
)

from performance import record_game


def create_history(difficulty, results, adjustment=0):
    history = []

    for status in results:
        record_game(
            history,
            difficulty,
            4,
            status,
            50,
            adjustment
        )

    return history


def test_default_beginner():
    settings = get_dynamic_settings("Beginner")

    assert settings["attempt_limit"] == 7
    assert settings["high"] == 10


def test_default_expert():
    settings = get_dynamic_settings("Expert")

    assert settings["attempt_limit"] == 6
    assert settings["high"] == 500


def test_beginner_extra_attempts():
    settings = get_dynamic_settings("Beginner", 2)

    assert settings["attempt_limit"] == 9


def test_expert_expanded_range():
    settings = get_dynamic_settings("Expert", 2)

    assert settings["high"] == 1000


def test_beginner_losing():
    history = create_history("Beginner", ["lost"] * 5)

    settings = recommend_dynamic_settings(history, "Beginner")

    assert settings["difficulty"] == "Beginner"
    assert settings["attempt_limit"] == 8
    assert settings["adjustment"] == 1


def test_expert_winning():
    history = create_history("Expert", ["won"] * 5)

    settings = recommend_dynamic_settings(history, "Expert")

    assert settings["difficulty"] == "Expert"
    assert settings["high"] == 750
    assert settings["adjustment"] == 1


def test_beginner_improvement():
    history = create_history("Beginner", ["won"] * 5, 2)

    settings = recommend_dynamic_settings(history, "Beginner", 2)

    assert settings["attempt_limit"] == 8
    assert settings["adjustment"] == 1


def test_expert_decline():
    history = create_history("Expert", ["lost"] * 5, 2)

    settings = recommend_dynamic_settings(history, "Expert", 2)

    assert settings["high"] == 750
    assert settings["adjustment"] == 1


def test_no_repeated_adjustment():
    history = create_history("Expert", ["won"] * 5)

    settings = recommend_dynamic_settings(history, "Expert", 1)

    assert settings["high"] == 750
    assert settings["adjustment"] == 1


def test_continuous_adjustment():
    history = create_history("Expert", ["won"] * 5)

    for i in range(3):
        record_game(history, "Expert", 4, "won", 50, 1)

    settings = recommend_dynamic_settings(history, "Expert", 1)

    assert settings["high"] == 1000
    assert settings["adjustment"] == 2


def test_adaptive_locked():
    history = create_history("Beginner", ["lost"] * 4)

    settings = recommend_dynamic_settings(history, "Beginner")

    assert settings["attempt_limit"] == 7
    assert settings["adjustment"] == 0


def test_negative_adjustment():
    settings = get_dynamic_settings("Beginner", -1)

    assert settings["attempt_limit"] == 7
    assert settings["adjustment"] == 0


def test_normal_promotion():
    history = create_history("Normal", ["won"] * 5)

    settings = recommend_dynamic_settings(history, "Normal")

    assert settings["difficulty"] == "Hard"


def test_normal_demotion():
    history = create_history("Normal", ["lost"] * 5)

    settings = recommend_dynamic_settings(history, "Normal")

    assert settings["difficulty"] == "Easy"
