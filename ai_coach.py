import json
from guardrails import sanitize_performance
from google import genai
from google.genai import types
from retrieval import retrieve_strategies


def generate_coaching(api_key, performance_summary):

    try:

        performance_summary = sanitize_performance(
            performance_summary
        )

        try:
            relevant_strategies = retrieve_strategies(
        performance_summary
            )

        except (OSError, ValueError, KeyError, TypeError):
            relevant_strategies = []

        coaching_context = {
            "player_performance": performance_summary,
            "retrieved_strategies": relevant_strategies
        }

        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=20000)
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=json.dumps(coaching_context),
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a friendly AI coach for a number "
                    "guessing game. "
                    "Analyze the player's recent performance "
                    "and use the retrieved strategies to provide "
                    "personalized coaching. "
                    "If no retrieved strategies are available, "
                    "use the player's performance statistics "
                    "to provide general guessing advice. "
                    "Explain why the recommended strategies "
                    "are useful for this specific player. "
                    "Do not simply repeat the strategies word for word. "
                    "Be encouraging, concise, and practical. "
                    "Never claim to know the secret number. "
                    "Never guarantee that the player will win."
                ),
                max_output_tokens=500,
                temperature=0.7
            )
        )

        if response.text:
            return response.text

        return "AI coaching is temporarily unavailable."

    except Exception:
        return (
            "AI coaching is temporarily unavailable. "
            "You can continue playing normally."
        )
