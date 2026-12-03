
from logic_utils import get_temperature_hint, get_progress_hint


def test_correct_guess():
    assert "Correct" in get_temperature_hint(50, 50, 1, 100)


def test_extremely_hot():
    assert "Extremely hot" in get_temperature_hint(49, 50, 1, 100)


def test_hot():
    assert "Hot" in get_temperature_hint(47, 50, 1, 100)


def test_warm():
    assert "Warm" in get_temperature_hint(42, 50, 1, 100)


def test_cold():
    assert "Cold" in get_temperature_hint(30, 50, 1, 100)


def test_freezing():
    assert "Freezing" in get_temperature_hint(10, 50, 1, 100)


def test_getting_warmer():
    assert "Getting warmer" in get_progress_hint(40, 20, 50)


def test_getting_colder():
    assert "Getting colder" in get_progress_hint(20, 40, 50)


def test_same_distance():
    assert get_progress_hint(60, 40, 50) == "Still here?"


def test_first_guess():
    assert get_progress_hint(30, None, 50) == ""


def test_winning_progress():
    assert get_progress_hint(50, 40, 50) == ""
