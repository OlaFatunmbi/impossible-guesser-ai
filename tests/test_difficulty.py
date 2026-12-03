import pytest

from logic_utils import (
    get_range_for_difficulty,
    get_attempt_limit
)


@pytest.mark.parametrize(
    "difficulty, expected_range, expected_attempts",
    [
        ("Beginner", (1, 10), 7),
        ("Easy", (1, 20), 6),
        ("Normal", (1, 100), 8),
        ("Hard", (1, 200), 7),
        ("Expert", (1, 500), 6),
    ]
)
def test_difficulty_settings(
        difficulty, expected_range, expected_attempts
):
    assert get_range_for_difficulty(difficulty) == expected_range
    assert get_attempt_limit(difficulty) == expected_attempts


def test_invalid_difficulty():
    assert get_range_for_difficulty("Unknown") == (1, 100)
    assert get_attempt_limit("Unknown") == 8
