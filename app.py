import random
import streamlit as st
from ai_coach import generate_coaching

from logic_utils import (
    get_range_for_difficulty,
    get_attempt_limit,
    parse_guess,
    check_guess,
    update_score,
    get_temperature_hint,
    get_progress_hint,
)

from performance import (
    record_game,
    analyze_performance,
    analyze_recent_performance,
    get_current_streak,
    is_adaptive_ready,
)

from difficulty_engine import (
    recommend_difficulty,
    DIFFICULTY_LEVELS,
    get_dynamic_settings,
    recommend_dynamic_settings
)

st.set_page_config(
    page_title="The Impossible Guesser 2.0",
    page_icon="🎮"
)

st.title("🎮 The Impossible Guesser 2.0")
st.caption("Think smarter. Guess better.")

st.sidebar.header("Game Settings")
enable_ai_coach = st.sidebar.checkbox(
    "Enable AI Coach",
    value=True
)
game_in_progress = (
        st.session_state.get("status") == "playing"
        and st.session_state.get("attempts", 0) > 0
)

game_mode = st.sidebar.radio(
    "Game Mode",
    ["Manual", "Adaptive"],
    index=0,
    disabled=game_in_progress
)


if "adaptive_difficulty" not in st.session_state:
    st.session_state.adaptive_difficulty = "Normal"

if "adaptive_adjustment" not in st.session_state:
    st.session_state.adaptive_adjustment = 0

if "manual_difficulty" not in st.session_state:
    st.session_state.manual_difficulty = "Normal"

if game_mode == "Manual":
    difficulty = st.sidebar.selectbox(
        "Difficulty",
        DIFFICULTY_LEVELS,
        key="manual_difficulty",
        disabled=game_in_progress
    )
else:
    difficulty = st.session_state.adaptive_difficulty
    st.sidebar.write(f"Current Difficulty: {difficulty}")

if game_in_progress:
    st.sidebar.caption(
        "Finish your current game or start a new game to change settings."
    )

if game_mode == "Adaptive":
    adjustment = st.session_state.adaptive_adjustment
else:
    adjustment = 0

settings = get_dynamic_settings(difficulty, adjustment)

low = settings["low"]
high = settings["high"]
attempt_limit = settings["attempt_limit"]

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")



def reset_game():

    st.session_state.secret = random.randint(low, high)
    st.session_state.attempts = 0
    st.session_state.score = 0
    st.session_state.status = "playing"
    st.session_state.history = []
    st.session_state.difficulty = difficulty
    st.session_state.feedback = []

    st.session_state.active_settings = (
        game_mode,
        difficulty,
        low,
        high,
        attempt_limit
    )

    st.session_state.round_id = (
            st.session_state.get("round_id", 0) + 1
    )



if "game_history" not in st.session_state:
    st.session_state.game_history = []

current_settings = (
    game_mode,
    difficulty,
    low,
    high,
    attempt_limit
)

if (
        "secret" not in st.session_state
        or st.session_state.get("active_settings") != current_settings
):
    reset_game()



st.subheader("Make a guess")

st.info(f"Guess a number between {low} and {high}.")

raw_guess = st.text_input(
    "Enter your guess:",
    key=f'guess_input_{st.session_state.round_id}',
    disabled=st.session_state.status != "playing"
)

col1, col2, col3 = st.columns(3)

with col1:
    submit = st.button(
        "Submit Guess 🚀",
        disabled=st.session_state.status != "playing"
    )

with col2:
    new_game = st.button("New Game 🔁")

with col3:
    show_hint = st.checkbox("Show hints", value=True)


if new_game:
    if game_mode == "Adaptive":
        if st.session_state.status in ("won", "lost"):

            settings = recommend_dynamic_settings(
                st.session_state.game_history,
                difficulty,
                adjustment
            )

            st.session_state.adaptive_difficulty = settings["difficulty"]
            st.session_state.adaptive_adjustment = settings["adjustment"]

            difficulty = settings["difficulty"]
            adjustment = settings["adjustment"]
            low = settings["low"]
            high = settings["high"]
            attempt_limit = settings["attempt_limit"]

    reset_game()
    st.rerun()


if submit and st.session_state.status == "playing":

    ok, guess_int, err = parse_guess(
        raw_guess, low, high
    )

    if not ok:
        st.error(err)

    else:
        previous_guess = None

        if st.session_state.history:
            previous_guess = st.session_state.history[-1]

        st.session_state.attempts += 1
        st.session_state.history.append(guess_int)

        outcome, message = check_guess(
            guess_int,
            st.session_state.secret
        )

        temperature = get_temperature_hint(
            guess_int,
            st.session_state.secret,
            low,
            high
        )

        progress = get_progress_hint(
            guess_int,
            previous_guess,
            st.session_state.secret
        )

        st.session_state.feedback = [
            message,
            temperature,
            progress
        ]

        st.session_state.score = update_score(
            current_score=st.session_state.score,
            outcome=outcome,
            attempt_number=st.session_state.attempts
        )

        if outcome == "Win":
            st.session_state.status = "won"

        elif st.session_state.attempts >= attempt_limit:
            st.session_state.status = "lost"

        if st.session_state.status in ("won", "lost"):
            record_game(
                st.session_state.game_history,
                difficulty,
                st.session_state.attempts,
                st.session_state.status,
                st.session_state.score,
                adjustment
            )

        st.rerun()


if st.session_state.status == "won":
    st.success(
        f"You won! The secret was "
        f"{st.session_state.secret}."
    )

elif st.session_state.status == "lost":
    st.error(
        f"Game over! The secret was "
        f"{st.session_state.secret}."
    )

elif show_hint:
    for hint in st.session_state.feedback:
        if hint:
            st.warning(hint)


st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Attempts Left",
        attempt_limit - st.session_state.attempts
    )

with col2:
    st.metric("Score", st.session_state.score)

with col3:
    st.metric("Guesses", len(st.session_state.history))


st.subheader("Guess History")

if st.session_state.history:
    st.write(
        ", ".join(
            str(guess)
            for guess in st.session_state.history
        )
    )
else:
    st.caption("No guesses yet.")


st.divider()
st.subheader("Player Performance")

overall = analyze_performance(
    st.session_state.game_history
)

recent = analyze_recent_performance(
    st.session_state.game_history
)

streak = get_current_streak(
    st.session_state.game_history
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Games Played", overall["total_games"])

with col2:
    st.metric("Wins", overall["wins"])

with col3:
    st.metric("Losses", overall["losses"])


col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Win Rate", f'{overall["win_rate"]}%')

with col2:
    st.metric("Average Attempts", overall["average_attempts"])

with col3:
    st.metric("Average Score", overall["average_score"])


st.subheader("Recent Performance")

st.caption("Based on your last five completed games.")

st.write(f'Recent win rate: {recent["win_rate"]}%')

if streak["status"] == "won":
    st.success(f'Winning streak: {streak["count"]}')

elif streak["status"] == "lost":
    st.warning(f'Losing streak: {streak["count"]}')


st.divider()
st.subheader("AI Adaptive Difficulty")

if is_adaptive_ready(st.session_state.game_history):
    st.success("Adaptive difficulty unlocked!")

    if game_mode == "Adaptive":
        recommended = recommend_dynamic_settings(
            st.session_state.game_history,
            difficulty,
            adjustment
        )
    else:
        recommended = get_dynamic_settings(
            recommend_difficulty(
                st.session_state.game_history,
                difficulty
            )
        )

    st.write(f"Current difficulty: {difficulty}")
    st.write(f"Recommended difficulty: {recommended['difficulty']}")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Recommended Attempts",
            recommended["attempt_limit"],
            recommended["attempt_limit"] - attempt_limit
        )

    with col2:
        st.metric(
            "Recommended Maximum Number",
            recommended["high"],
            recommended["high"] - high
        )

    if (
            recommended["difficulty"] != difficulty
            or recommended["attempt_limit"] != attempt_limit
            or recommended["high"] != high
    ):
        st.info("A difficulty adjustment is recommended.")

        if game_mode == "Adaptive":
            st.caption(
                "This adjustment will apply when you start a new game after completing this round."
            )

        elif st.session_state.status in ("won", "lost"):
            def accept_recommendation():
                st.session_state.manual_difficulty = recommended["difficulty"]

            st.button(
                "Accept Recommendation",
                on_click=accept_recommendation
            )

    else:
        st.caption("Your current difficulty is appropriate.")

else:
    completed = overall["total_games"]
    remaining = 5 - completed

    st.progress(completed / 5)
    st.info(
        f"Complete {remaining} more game(s) to unlock adaptive difficulty."
    )


st.divider()

if enable_ai_coach:
    st.subheader("🧠 AI Game Coach")

    current_coaching_state = (
        overall["total_games"],
        difficulty,
        low,
        high,
        attempt_limit
    )

    if "ai_advice" not in st.session_state:
        st.session_state.ai_advice = ""

    if (
            st.session_state.get("coaching_state")
            != current_coaching_state
    ):
        st.session_state.ai_advice = ""
        st.session_state.coaching_state = current_coaching_state

    if is_adaptive_ready(st.session_state.game_history):

        st.caption(
            "Receive personalized advice based on your recent performance."
        )

        if st.button("Get AI Coaching"):

            performance_summary = {
                "total_games": overall["total_games"],
                "recent_games": recent["total_games"],
                "recent_wins": recent["wins"],
                "recent_losses": recent["losses"],
                "recent_win_rate": recent["win_rate"],
                "average_attempts": recent["average_attempts"],
                "average_score": recent["average_score"],
                "streak_status": streak["status"],
                "streak_count": streak["count"],
                "difficulty": difficulty,
                "minimum_number": low,
                "maximum_number": high,
                "attempt_limit": attempt_limit
            }

            with st.spinner("AI is analyzing your performance..."):
                try:
                    response = generate_coaching(
                        st.secrets["GEMINI_API_KEY"],
                        performance_summary
                    )

                    st.session_state.ai_advice = (
                            response or "No coaching response received. Please try again."
                    )

                except Exception:
                    st.session_state.ai_advice = (
                        "AI coaching is temporarily unavailable. "
                        "You can continue playing normally."
                    )

        if st.session_state.ai_advice:
            st.info(st.session_state.ai_advice)

    else:
        remaining = max(0, 5 - overall["total_games"])

        st.info(
            f"Complete {remaining} more game(s) to unlock AI coaching."
        )

st.divider()
st.caption("The Impossible Guesser 2.0")