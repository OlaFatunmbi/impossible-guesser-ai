def get_range_for_difficulty(difficulty: str):
    if difficulty == "Beginner":
        return 1, 10

    if difficulty == "Easy":
        return 1, 20

    if difficulty == "Normal":
        return 1, 100

    if difficulty == "Hard":
        return 1, 200

    if difficulty == "Expert":
        return 1, 500

    return 1, 100


def get_attempt_limit(difficulty: str):
    limits = {
        "Beginner": 7,
        "Easy": 6,
        "Normal": 8,
        "Hard": 7,
        "Expert": 6
    }

    return limits.get(difficulty, 8)



def parse_guess(raw: str, low: int, high: int):
    if raw is None or raw == "":
        return False, None, "Enter a guess."

    try:
        if "." in raw:
            value = int(float(raw))
        else:
            value = int(raw)
    except (ValueError, TypeError, OverflowError):
        return False, None, "That is not a number."

    if value < low or value > high:
        return False, None, f"Enter a number between {low} and {high}."

    return True, value, None


def check_guess(guess, secret):
    if guess == secret:
        return "Win", "🎉 Correct!"

    if guess > secret:
        return "Too High", "📉 Go LOWER!"

    return "Too Low", "📈 Go HIGHER!"


def update_score(current_score: int, outcome: str, attempt_number: int):
    if outcome == "Win":
        points = max(10, 100 - 10 * (attempt_number - 1))
        return current_score + points

    if outcome == "Too High" or outcome == "Too Low":
        return current_score - 5

    return current_score


def get_temperature_hint(guess, secret, low, high):
    distance = abs(guess - secret)
    range_size = max(1, high - low)
    proximity = distance / range_size

    if distance == 0:
        return "🎉 Correct!"

    if proximity <= 0.02:
        return "🔥 Extremely hot!"

    if proximity <= 0.05:
        return "🔥 Hot!"

    if proximity <= 0.10:
        return "🌤️ Warm!"

    if proximity <= 0.25:
        return "❄️ Cold!"

    return "🧊 Freezing!"


def get_progress_hint(guess, previous_guess, secret):
    if previous_guess is None or guess == secret:
        return ""

    current_distance = abs(guess - secret)
    previous_distance = abs(previous_guess - secret)

    if current_distance < previous_distance:
        return "📈 Getting warmer!"

    if current_distance > previous_distance:
        return "📉 Getting colder!"

    return "Still here?"
