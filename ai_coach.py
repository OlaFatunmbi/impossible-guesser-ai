
from google import genai
from google.genai import types


def generate_coaching(api_key, performance_summary):

    try:
        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=20000)
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=str(performance_summary),
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are a friendly coach for a number "
                    "guessing game. Analyze player performance "
                    "and provide personalized strategies. "
                    "Be encouraging and concise. "
                    "Never claim to know the secret number."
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
