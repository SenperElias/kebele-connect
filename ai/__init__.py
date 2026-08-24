"""
AI Service Layer package.

This package isolates all AI-provider-specific code (Gemini, and later
Groq if added) behind a common interface defined in ai_router_service.py.
Nothing outside this package should ever import google.generativeai
or any provider SDK directly - that keeps the AI provider swappable.
"""
