# AI Model Card

## The Impossible Guesser 2.0

## 1. Model Information

- Model Name: Gemini 3.5 Flash-Lite
- Model Identifier: gemini-3.5-flash-lite
- Model Provider: Google
- Model Type: Generative Large Language Model
- Integration: Google Gen AI SDK
- Application: The Impossible Guesser 2.0
- Developer: Ola Fatunmbi

## 2. Model Overview

The Gemini model is integrated into The Impossible
Guesser 2.0 to provide personalized coaching based
on player performance.

The model analyzes approved performance statistics
and relevant strategies retrieved from a local
knowledge base to generate personalized advice.

The model is accessed through an external API.
It was not independently trained or fine-tuned
for this project.

## 3. Intended Use

The model is intended to:

- Analyze recent player performance.
- Identify opportunities for improvement.
- Recommend effective guessing strategies.
- Encourage players experiencing repeated losses.
- Help successful players improve their efficiency.
- Provide personalized and constructive feedback.

Coaching becomes available after five completed games
and is supported in both Manual and Adaptive modes.

## 4. Out-of-Scope Uses

The model is not intended to:

- Predict or reveal the secret number.
- Guarantee successful game outcomes.
- Directly modify game difficulty.
- Modify player scores.
- Control game outcomes.
- Access sensitive user information.
- Provide advice unrelated to the game.

## 5. Model Inputs

The model receives approved performance information,
including:

- Total completed games
- Recent wins and losses
- Recent win rate
- Average attempts
- Average score
- Winning or losing streak
- Current difficulty
- Number range
- Attempt limit
- Retrieved guessing strategies

The secret number and individual guess history
are excluded from the coaching payload.

## 6. Model Outputs

The model generates natural-language coaching
recommendations tailored to player performance.

Examples of potential recommendations include:

- Using binary search.
- Avoiding repeated guesses.
- Managing available attempts.
- Interpreting temperature hints.
- Improving guessing efficiency.

The responses are dynamically generated rather than
selected from predetermined coaching messages.

## 7. Model Configuration

| Parameter | Value |
|-----------|-------|
| Model | gemini-3.5-flash-lite |
| Temperature | 0.7 |
| Maximum Output Tokens | 500 |
| HTTP Timeout | 20 seconds |
| Coaching Activation | After five completed games |
| Retrieval Limit | Up to three strategies |

The model is called when the player requests coaching,
reducing unnecessary API usage.

## 8. Retrieval-Augmented Generation

The application implements a lightweight RAG system
using a local JSON knowledge base.

The retrieval engine identifies player performance
patterns and ranks strategies based on matching tags.

The most relevant strategies are included in the
model request as additional context.

This approach improves the grounding of coaching
without requiring model retraining or a vector database.

## 9. Safety and Security Guardrails

The application implements the following protections:

- Approved performance field allowlist.
- Sensitive information filtering.
- Numeric input validation.
- Restricted difficulty and streak values.
- API key protection using Streamlit secrets.
- Instructions against revealing the secret number.
- Instructions against guaranteeing successful outcomes.
- Separation between AI coaching and game logic.

The AI model has no direct authority to modify
game state or execute gameplay actions.

## 10. Evaluation and Testing

The AI integration is evaluated using automated
tests and manual gameplay testing.

Automated testing covers:

- Successful AI responses.
- Empty AI responses.
- API and network failures.
- Strategy retrieval accuracy.
- Performance pattern detection.
- Sensitive information filtering.
- Invalid performance statistics.
- Unauthorized instruction filtering.
- Missing or corrupted knowledge base handling.

Mocked API responses are used to support repeatable
testing without consuming API quota.

Manual testing evaluates whether coaching appears
in both game modes and whether the recommendations
are relevant to player performance.

Automated integration tests do not independently
establish the accuracy of every generated response.

## 11. Reliability and Fallback Behavior

If the knowledge base becomes unavailable,
the application can request general coaching
using approved performance statistics.

If the Gemini API becomes unavailable,
the application displays a fallback message
and allows gameplay to continue.

AI coaching is optional and is not required
for the core game to function.

## 12. Known Limitations

- Generated advice may occasionally be inaccurate.
- Responses may vary for identical inputs.
- Coaching depends on an internet connection.
- API usage is subject to provider limits.
- The knowledge base contains a limited collection
  of guessing strategies.
- Performance history is session-based.
- Guardrails reduce risk but cannot guarantee
  perfectly accurate or appropriate responses.
- The underlying model's training data was not
  independently examined for this project.

## 13. Ethical Considerations

The application minimizes the information shared
with the external AI provider.

Players retain control over whether AI coaching
is enabled and requested.

The system does not intentionally collect personal
identifiers or sensitive personal information
for coaching.

AI recommendations are presented as guidance,
not guaranteed solutions.

## 14. Human Oversight

Players remain responsible for their guesses
and gameplay decisions.

The developer evaluates application behavior
through manual testing and automated validation.

The adaptive difficulty engine uses deterministic
rules, while Gemini is responsible for generating
personalized coaching.

## 15. Future Improvements

- Expand the strategy knowledge base.
- Introduce structured AI response validation.
- Evaluate coaching quality using defined metrics.
- Improve long-term personalization.
- Compare different generative AI models.
- Introduce semantic strategy retrieval.
