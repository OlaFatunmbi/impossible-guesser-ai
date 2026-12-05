# System Architecture

## The Impossible Guesser 2.0

The application uses a modular architecture that separates
gameplay, performance analysis, adaptive difficulty,
strategy retrieval, AI coaching, and security.

```mermaid
flowchart TD

    Player[Player] --> UI[Streamlit Interface - app.py]

    UI --> Game[Game Logic - logic_utils.py]
    Game --> UI

    UI --> Performance[Performance - performance.py]
    Performance --> History[(Session Game History)]

    Performance --> Difficulty[Adaptive Difficulty - difficulty_engine.py]
    Difficulty --> UI

    Performance --> Guardrails[Security - guardrails.py]

    Guardrails --> Retrieval[Strategy Retrieval - retrieval.py]
    KB[(Strategy Knowledge Base - strategies.json)] --> Retrieval

    Guardrails --> Coach[AI Coach - ai_coach.py]
    Retrieval --> Coach

    Coach --> Gemini[Google Gemini API]
    Gemini --> Coach

    Coach --> UI

    classDef interface fill:#2563eb,color:#fff,stroke:#1d4ed8
    classDef logic fill:#475569,color:#fff,stroke:#334155
    classDef ai fill:#7c3aed,color:#fff,stroke:#6d28d9
    classDef storage fill:#d97706,color:#fff,stroke:#b45309
    classDef security fill:#15803d,color:#fff,stroke:#166534

    class UI interface
    class Game,Performance,Difficulty logic
    class Coach,Gemini,Retrieval ai
    class History,KB storage
    class Guardrails security
```

## Component Responsibilities

| Component | Responsibility |
|-----------|----------------|
| app.py | User interface and application coordination |
| logic_utils.py | Guess validation, scoring, and hints |
| performance.py | Player statistics and performance analysis |
| difficulty_engine.py | Rule-based adaptive difficulty |
| guardrails.py | Input sanitization and sensitive data protection |
| retrieval.py | Relevant strategy selection |
| strategies.json | Local strategy knowledge base |
| ai_coach.py | AI request construction and response handling |
| Gemini API | Personalized coaching generation |
| Session State | Temporary game and performance storage |

## Data Flow

1. The player interacts with the Streamlit interface.
2. Game logic validates guesses and generates feedback.
3. Completed game results are recorded in session state.
4. Performance statistics are calculated.
5. The difficulty engine evaluates player performance.
6. When coaching is requested, guardrails filter the data.
7. The retrieval engine selects relevant strategies.
8. The AI coach sends approved statistics and strategies
   to Gemini.
9. Gemini generates personalized coaching.
10. The application displays the coaching to the player.

## Security Boundary

The secret number remains within the local gameplay
environment and is excluded from the AI coaching payload.

The generative AI model cannot directly modify the
secret number, score, difficulty, or game outcome.

## Reliability

The modular architecture allows gameplay to continue
when the external AI service is unavailable.

If strategy retrieval fails, the AI coach can generate
general advice using approved performance statistics.
