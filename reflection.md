# Project Reflection — The Impossible Guesser 2.0

## Project Development

My goal for this project was to transform my original number guessing game into a stronger, smarter, and more reliable applied AI system. Rather than simply adding artificial intelligence to the existing game, I wanted to create an experience that adapts to individual players and helps them improve.

## Design Decisions

One of my main contributions was introducing two game modes: Manual and Adaptive. I wanted players to have the freedom to select their own difficulty while also having the option to let the system adjust difficulty based on their performance.
I decided that five completed games would provide an initial performance sample without making players wait too long. I also wanted the system to continuously analyze performance rather than make a single recommendation.
Another important decision was allowing additional attempts for struggling Beginner players and expanding the number range for successful Expert players.

## Challenges

One of the biggest challenges was integrating an external AI model. I encountered API limitations, dependency installation problems, and model availability issues. I eventually established a working connection with Google's Gemini API.
I also encountered issues involving difficulty adjustments, session state, and AI coaching responses. Resolving these problems helped me better understand how different software components communicate and depend on one another.

## Knowledge and Skills Gained

Throughout this project, I developed a better understanding of:
- Modular software architecture.
- Generative AI integration.
- Retrieval-Augmented Generation (RAG).
- Rule-based adaptive systems.
- Automated testing and mock testing.
- API integration and error handling.
- AI security guardrails.
- Git and GitHub version control.
- Technical documentation.
I learned that developing an AI-powered application involves more than generating responses. Reliability, security, testing, and the overall user experience are equally important.

## Future Improvements

If I continue developing this project, I would like to introduce persistent player profiles, long-term performance tracking, additional game modes, and more advanced personalization.
I would also like to deploy the application publicly so other users can experience the game and provide feedback.

## Conclusion

The Impossible Guesser 2.0 demonstrates my progress in software engineering and applied artificial intelligence. I successfully expanded a basic guessing game into a modular system that combines gameplay, performance analysis, adaptive difficulty, generative AI, and strategy retrieval.
This project helped me gain practical experience in developing, testing, debugging, and documenting an AI-powered application. It also increased my confidence in building more advanced software projects in the future.