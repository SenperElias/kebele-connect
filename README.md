# Kebele Connect — AI-Assisted Municipal Utility & Issue Router

A Streamlit application that lets citizens report municipal/kebele-level
issues (water, electricity, roads, waste, security) in plain text, and
uses an AI model (Google Gemini) to classify the issue, assign a
department and urgency level, and generate a clean formal summary for
routing.

## Architecture

```
Streamlit UI (app.py)
        |
        v
IssueService (issue_service.py)   <-- business logic / orchestration
        |
        +--> IssueRepository (repository.py)   <-- SQLite persistence
        |
        v
AIRouterService (ai/ai_router_service.py)   <-- abstract interface
        |
        v
GeminiRouterProvider (ai/gemini_provider.py)   <-- concrete implementation
        |
        v
Gemini API
```

Each layer only talks to the layer directly below it. The UI never
calls the AI provider directly, and the AI provider never touches the
database. This is what makes it possible to swap Gemini for another
provider later without touching business logic or UI code.

## Project Status

This project is being built incrementally, stage by stage:

- [x] Stage 1: Project architecture & folder structure
- [ ] Stage 2: Configuration (env loading)
- [ ] Stage 3: Core OOP models
- [ ] Stage 4: Business logic
- [ ] Stage 5: AI service
- [ ] Stage 6: AI prompt engineering
- [ ] Stage 7: User interface
- [ ] Stage 8: Data/session management
- [ ] Stage 9: Error handling
- [ ] Stage 10: Testing
- [ ] Stage 11: Final integration
- [ ] Stage 12: Documentation

## Setup

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your real Gemini API key
3. Run with `streamlit run app.py` (once Stage 7 is complete)

## Departments Handled

- Water Supply
- Electricity / Power
- Roads & Infrastructure
- Waste Management / Sanitation
- Security / Safety
- General Administration (fallback)
