from performance import (
    record_game,
    analyze_performance,
    analyze_recent_performance,
    get_difficulty_history,
    get_current_streak,
    is_adaptive_ready
)


def test_record_game():
    history = []

    record_game(history, "Easy", 3, "won", 80)

    assert len(history) == 1
    assert history[0]["difficulty"] == "Easy"
    assert history[0]["attempts"] == 3
    assert history[0]["status"] == "won"
    assert history[0]["score"] == 80


def test_ignore_unfinished_game():
    history = []

    record_game(history, "Easy", 2, "playing", 0)

    assert len(history) == 0


def test_empty_history():
    result = analyze_performance([])

    assert result["total_games"] == 0
    assert result["win_rate"] == 0
    assert result["average_attempts"] == 0
    assert result["average_score"] == 0


def test_performance_analysis():
    history = []

    record_game(history, "Easy", 3, "won", 80)
    record_game(history, "Easy", 6, "lost", -30)

    result = analyze_performance(history)

    assert result["total_games"] == 2
    assert result["wins"] == 1
    assert result["losses"] == 1
    assert result["win_rate"] == 50
    assert result["average_attempts"] == 4.5
    assert result["average_score"] == 25


def test_recent_performance():
    history = []

    record_game(history, "Easy", 6, "lost", -30)

    for i in range(5):
        record_game(history, "Easy", 3, "won", 80)

    result = analyze_recent_performance(history)

    assert result["total_games"] == 5
    assert result["win_rate"] == 100


def test_difficulty_history():
    history = []

    record_game(history, "Easy", 3, "won", 80)
    record_game(history, "Normal", 8, "lost", -40)
    record_game(history, "Easy", 4, "won", 60)

    result = get_difficulty_history(history, "Easy")

    assert len(result) == 2


def test_winning_streak():
    history = []

    record_game(history, "Easy", 6, "lost", -30)
    record_game(history, "Easy", 3, "won", 80)
    record_game(history, "Easy", 4, "won", 60)

    assert get_current_streak(history) == {
        "status": "won",
        "count": 2
    }


def test_losing_streak():
    history = []

    record_game(history, "Easy", 3, "won", 80)
    record_game(history, "Easy", 6, "lost", -30)
    record_game(history, "Easy", 6, "lost", -30)
    record_game(history, "Easy", 6, "lost", -30)

    assert get_current_streak(history) == {
        "status": "lost",
        "count": 3
    }


def test_empty_streak():
    assert get_current_streak([]) == {
        "status": None,
        "count": 0
    }


def test_adaptive_not_ready():
    history = []

    for i in range(4):
        record_game(history, "Easy", 3, "won", 80)

    assert is_adaptive_ready(history) is False


def test_adaptive_ready():
    history = []

    for i in range(5):
        record_game(history, "Easy", 3, "won", 80)

    assert is_adaptive_ready(history) is True


def test_adaptive_continues_after_five_games():
    history = []

    for i in range(8):
        record_game(history, "Easy", 3, "won", 80)

    assert is_adaptive_ready(history) is True
