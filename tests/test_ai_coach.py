import json

from unittest.mock import patch, MagicMock
from ai_coach import generate_coaching


SAMPLE_PERFORMANCE = {
    "games_played": 5,
    "wins": 1,
    "losses": 4,
    "win_rate": 20,
    "difficulty": "Normal"
}


@patch("ai_coach.genai.Client")
def test_successful_ai_response(mock_client):

    mock_response = MagicMock()
    mock_response.text = "Try starting in the middle of the range."

    mock_client.return_value.models.generate_content.return_value = mock_response

    result = generate_coaching("fake-key", SAMPLE_PERFORMANCE)

    assert result == "Try starting in the middle of the range."


@patch("ai_coach.genai.Client")
def test_empty_ai_response(mock_client):

    mock_response = MagicMock()
    mock_response.text = ""

    mock_client.return_value.models.generate_content.return_value = mock_response

    result = generate_coaching("fake-key", SAMPLE_PERFORMANCE)

    assert result == "AI coaching is temporarily unavailable."


@patch("ai_coach.genai.Client")
def test_api_failure(mock_client):

    mock_client.return_value.models.generate_content.side_effect = Exception(
        "API unavailable"
    )

    result = generate_coaching("fake-key", SAMPLE_PERFORMANCE)

    assert "You can continue playing normally." in result


@patch("ai_coach.genai.Client")
def test_connection_failure(mock_client):

    mock_client.side_effect = ConnectionError(
        "Network unavailable"
    )

    result = generate_coaching("fake-key", SAMPLE_PERFORMANCE)

    assert "AI coaching is temporarily unavailable." in result


@patch("ai_coach.genai.Client")
def test_performance_data_sent(mock_client):

    mock_response = MagicMock()
    mock_response.text = "Keep practicing!"

    mock_client.return_value.models.generate_content.return_value = mock_response

    generate_coaching("fake-key", SAMPLE_PERFORMANCE)

    arguments = (
        mock_client.return_value.models.generate_content.call_args.kwargs
    )

    context = json.loads(arguments["contents"])

    assert context["player_performance"] == SAMPLE_PERFORMANCE
    assert len(context["retrieved_strategies"]) > 0
    assert arguments["model"] == "gemini-3.5-flash-lite"
