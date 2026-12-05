# The Impossible Guesser 2.0

## Project Overview

The Impossible Guesser 2.0 is an AI-powered number
guessing game that adapts to player performance and
provides personalized coaching.

This project extends the original Game Glitch
Investigator into a modular applied AI system that
combines traditional game logic, performance analysis,
adaptive difficulty, generative AI, and
Retrieval-Augmented Generation (RAG).

## Project Objectives

- Create an intelligent and engaging gaming experience.
- Analyze player performance continuously.
- Automatically adjust difficulty based on performance.
- Generate personalized AI coaching.
- Improve AI responses using a strategy knowledge base.
- Implement security guardrails and reliable error handling.
- Validate system functionality through automated testing.

## Key Features

### Manual Mode

Players can select their preferred difficulty and
receive AI coaching without automatic difficulty changes.

### Adaptive Mode

The system analyzes player performance after five
completed games and continuously evaluates recent
results to recommend or automatically adjust difficulty.

Players experiencing repeated losses receive easier
conditions, while consistently successful players
receive more challenging conditions.

### Difficulty Levels

| Difficulty | Number Range | Base Attempts |
|------------|--------------|---------------|
| Beginner   | 1-10         | 7             |
| Easy       | 1-20         | 6             |
| Normal     | 1-100        | 8             |
| Hard       | 1-200        | 7             |
| Expert     | 1-500        | 6             |

Dynamic adjustments can provide additional attempts
at Beginner difficulty or expand the number range
at Expert difficulty.

### Intelligent Guessing Hints

- Higher and lower feedback
- Temperature-based hints
- Getting warmer or colder feedback
- Guess history
- Performance-based scoring

### AI Game Coach

The application integrates Google's Gemini AI model
to generate personalized coaching based on:

- Recent win rate
- Average attempts
- Average score
- Winning and losing streaks
- Current difficulty settings

Coaching is optional and generated on demand.

### Retrieval-Augmented Generation (RAG)

The system retrieves relevant guessing strategies
from a local JSON knowledge base.

Strategies are ranked using matching performance
tags and supplied to Gemini as additional context.

This allows the AI to generate more relevant and
grounded coaching recommendations.

### AI Guardrails

- Approved performance field allowlist
- Sensitive information filtering
- Numeric input validation
- Restricted AI access to game information
- Separation between AI coaching and game logic
- Graceful handling of AI service failures

The secret number is not included in the AI coaching
payload.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- JSON
- Pytest
- Git
- GitHub
- IntelliJ IDEA
- Mermaid

## System Architecture

The application separates gameplay, performance
analysis, difficulty adjustment, strategy retrieval,
AI coaching, and security into independent modules.

The generative AI model provides coaching but does
not directly control game outcomes.

## Project Structure

```text
impossible-guesser-ai/
├── app.py
├── logic_utils.py
├── performance.py
├── difficulty_engine.py
├── ai_coach.py
├── retrieval.py
├── guardrails.py
├── knowledge_base/
│   └── strategies.json
├── tests/
├── assets/
├── diagrams/
├── requirements.txt
├── ai_interactions.md
├── reflection.md
├── .gitignore
└── README.md
```

## Application Screenshots

### Game Homepage

The main interface allows players to select their game
mode, difficulty level, and AI coaching preferences.

![Game Homepage](assets/homepage.png)

### Adaptive Difficulty

The system analyzes player performance and recommends
difficulty adjustments based on recent game results.

![Adaptive Difficulty](assets/adaptive_difficulty.png)

### Player Performance

The performance dashboard displays completed games,
wins, losses, win rate, average attempts, and scores.

![Player Performance](assets/player_performance.png)

### Personalized AI Coaching

The Gemini-powered AI coach generates personalized
recommendations using player performance statistics
and retrieved guessing strategies.

![AI Coaching](assets/ai_coaching.png)

### Automated Test Results

Pytest validates gameplay functionality, adaptive
difficulty, AI integration, strategy retrieval,
security guardrails, and error handling.

![Automated Test Results](assets/pytest_results.png)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/OlaFatunmbi/impossible-guesser-ai.git
cd impossible-guesser-ai
```

### 2. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Create a directory named `.streamlit`.

Inside the directory, create a file named `secrets.toml`.

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```

Never commit API keys or private credentials to GitHub.

### 4. Run the application

```bash
python3 -m streamlit run app.py
```

## Automated Testing

The project uses Pytest to validate:

- Core game logic
- Input validation
- Difficulty settings
- Performance analysis
- Adaptive difficulty
- Dynamic difficulty adjustments
- AI coaching
- RAG strategy retrieval
- Security guardrails
- API failure handling
- Knowledge base failure handling

Run the complete test suite:

```bash
python3 -m pytest -v --import-mode=importlib
```

AI integration tests use mocked API responses to avoid
unnecessary API requests and provide repeatable results.

## Reliability and Error Handling

The application is designed to continue functioning
when external AI services become unavailable.

If the knowledge base cannot be loaded, the AI coach
can generate advice using performance statistics alone.

If the AI service fails, the player can continue
playing normally.

## Current Limitations

- Player performance is stored within the current session.
- AI coaching requires an internet connection and API key.
- AI-generated recommendations may not always be accurate.
- API usage is subject to provider limits.
- Adaptive difficulty uses rule-based decision-making
  rather than a trained machine learning model.
- Strategy retrieval uses tag matching rather than
  semantic vector search.

## Future Improvements

- Persistent player profiles
- Long-term performance tracking
- Personalized player dashboards
- Additional game modes
- Expanded strategy knowledge base
- Semantic strategy retrieval
- Cloud deployment

## Additional Documentation

- [System Architecture](diagrams/architecture.md)
- [AI Model Card](model_card.md)

## Author

Ola Fatunmbi

Computer Science Student

California State University, Dominguez Hills

## Acknowledgments

This project was developed as an applied AI course
final project with AI-assisted development.

AI assistance was used for architecture
planning, implementation guidance, debugging, and testing.

I was key in feature selection,
implementation, testing, troubleshooting, and
verification of the application.
