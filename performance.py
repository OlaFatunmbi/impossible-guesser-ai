def record_game(
        game_history,
        difficulty,
        attempts,
        status,
        score,
        adjustment=0
):
    if status not in ("won", "lost"):
        return

    game = {
        "difficulty": difficulty,
        "attempts": attempts,
        "status": status,
        "score": score,
        "adjustment": adjustment
    }

    game_history.append(game)


def analyze_performance(game_history):
    total_games = len(game_history)

    wins = sum(
        1 for game in game_history
        if game["status"] == "won"
    )

    losses = total_games - wins

    if total_games == 0:
        win_rate = 0
        average_attempts = 0
        average_score = 0

    else:
        win_rate = (wins / total_games) * 100

        average_attempts = sum(
            game["attempts"] for game in game_history
        ) / total_games

        average_score = sum(
            game["score"] for game in game_history
        ) / total_games

    return {
        "total_games": total_games,
        "wins": wins,
        "losses": losses,
        "win_rate": round(win_rate, 2),
        "average_attempts": round(average_attempts, 2),
        "average_score": round(average_score, 2)
    }


def analyze_recent_performance(game_history):
    recent_games = game_history[-5:]

    return analyze_performance(recent_games)


def get_difficulty_history(game_history, difficulty):
    return [
        game for game in game_history
        if game["difficulty"] == difficulty
    ]


def get_current_streak(game_history):
    if not game_history:
        return {"status": None, "count": 0}

    latest_status = game_history[-1]["status"]
    count = 0

    for game in reversed(game_history):
        if game["status"] == latest_status:
            count += 1
        else:
            break

    return {
        "status": latest_status,
        "count": count
    }


def is_adaptive_ready(game_history):
    return len(game_history) >= 5
