import os
import json
from google import genai
from models import Department, Urgency


class AIClassificationError(Exception):
    """Raised when the AI service cannot be reached at all (bad key, network)."""
    pass


class IssueClassifierService:
    """
    Wraps the Gemini API call for classifying a citizen issue report.

    Kept as a single class for the simplified build. In the full
    architecture this would be split into an abstract AIRouterService
    interface + a GeminiRouterProvider implementation so other
    providers (Groq, etc.) could be swapped in without touching
    business logic. That split is documented but deferred here.
    """

    def __init__(self, api_key: str = None, model_name: str = "gemini-3.6-flash"):
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise AIClassificationError(
                "GEMINI_API_KEY not set. Check your .env file."
            )
        self._client = genai.Client(api_key=api_key)
        self._model_name = model_name

    def classify(self, description: str) -> dict:
        """Returns a validated dict: department, urgency, summary.
        Never raises on a malformed AI response - falls back instead.
        Only raises AIClassificationError if the request itself fails
        (bad key, network, etc.)."""
        prompt = self._build_prompt(description)
        try:
            response = self._client.models.generate_content(
                model=self._model_name, contents=prompt
            )
            raw_text = response.text.strip()
            raw_text = (
                raw_text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            )
            data = json.loads(raw_text)
            return self._validate(data)
        except (json.JSONDecodeError, KeyError, ValueError, AttributeError):
            return self._fallback_result()
        except Exception as e:
            raise AIClassificationError(f"AI request failed: {e}")

    def _build_prompt(self, description: str) -> str:
        departments = ", ".join(d.value for d in Department)
        urgencies = ", ".join(u.value for u in Urgency if u != Urgency.UNCLASSIFIED)
        return f"""You are a municipal issue triage assistant for an Ethiopian kebele office.
Classify the citizen issue below.

Issue: "{description}"

Return ONLY valid JSON, no markdown, no explanation, in exactly this format:
{{
  "department": "<one of: {departments}>",
  "urgency": "<one of: {urgencies}>",
  "summary": "<a short, formal 1-sentence summary of the issue>"
}}"""

    def _validate(self, data: dict) -> dict:
        valid_departments = {d.value for d in Department}
        valid_urgencies = {u.value for u in Urgency if u != Urgency.UNCLASSIFIED}

        department = data.get("department")
        urgency = data.get("urgency")
        summary = (data.get("summary") or "").strip()

        if department not in valid_departments or urgency not in valid_urgencies or not summary:
            return self._fallback_result()

        return {"department": department, "urgency": urgency, "summary": summary}

    def _fallback_result(self) -> dict:
        return {
            "department": Department.GENERAL.value,
            "urgency": Urgency.UNCLASSIFIED.value,
            "summary": "Could not automatically classify this issue - flagged for manual review.",
        }
