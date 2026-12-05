from retrieval import (
    load_strategies,
    identify_player_patterns,
    retrieve_strategies
)


def test_load_knowledge_base():
    strategies = load_strategies()

    assert len(strategies) == 8


def test_strategy_structure():
    strategies = load_strategies()

    for strategy in strategies:
        assert "id" in strategy
        assert "title" in strategy
        assert "tags" in strategy
        assert "strategy" in strategy


def test_low_win_rate():
    performance = {"recent_win_rate": 20}

    patterns = identify_player_patterns(performance)

    assert "low_win_rate" in patterns


def test_high_win_rate():
    performance = {"recent_win_rate": 80}

    patterns = identify_player_patterns(performance)

    assert "high_win_rate" in patterns


def test_balanced_performance():
    performance = {"recent_win_rate": 60}

    patterns = identify_player_patterns(performance)

    assert "balanced_performance" in patterns


def test_high_attempts():
    performance = {
        "average_attempts": 7,
        "attempt_limit": 8
    }

    patterns = identify_player_patterns(performance)

    assert "high_attempts" in patterns


def test_losing_streak():
    performance = {
        "streak_status": "lost",
        "streak_count": 3
    }

    patterns = identify_player_patterns(performance)

    assert "losing_streak" in patterns


def test_winning_streak():
    performance = {
        "streak_status": "won",
        "streak_count": 3
    }

    patterns = identify_player_patterns(performance)

    assert "winning_streak" in patterns


def test_low_score():
    performance = {"average_score": -15}

    patterns = identify_player_patterns(performance)

    assert "low_score" in patterns


def test_retrieve_struggling_player():
    performance = {
        "recent_win_rate": 20,
        "average_attempts": 7,
        "average_score": -10,
        "streak_status": "lost",
        "streak_count": 4,
        "attempt_limit": 8
    }

    strategies = retrieve_strategies(performance)

    titles = [strategy["title"] for strategy in strategies]

    assert "Binary Search" in titles
    assert "Avoid Repeated Guesses" in titles
    assert "Attempt Management" in titles


def test_retrieve_successful_player():
    performance = {
        "recent_win_rate": 100,
        "average_attempts": 3,
        "average_score": 80,
        "streak_status": "won",
        "streak_count": 5,
        "attempt_limit": 8
    }

    strategies = retrieve_strategies(performance)

    titles = [strategy["title"] for strategy in strategies]

    assert "Advanced Challenge" in titles


def test_retrieval_limit():
    performance = {
        "recent_win_rate": 20,
        "average_attempts": 7,
        "streak_status": "lost",
        "streak_count": 4
    }

    strategies = retrieve_strategies(performance, top_k=2)

    assert len(strategies) == 2


def test_empty_performance():
    strategies = retrieve_strategies({})

    assert isinstance(strategies, list)
    assert len(strategies) > 0


def test_relevance_ranking():
    performance = {
        "recent_win_rate": 20,
        "average_attempts": 7,
        "streak_status": "lost",
        "streak_count": 4,
        "attempt_limit": 8
    }

    patterns = identify_player_patterns(performance)
    strategies = retrieve_strategies(performance)

    scores = [
        len(set(strategy["tags"]) & set(patterns))
        for strategy in strategies
    ]

    assert scores == sorted(scores, reverse=True)
