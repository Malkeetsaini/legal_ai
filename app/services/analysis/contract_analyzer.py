import json

from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    CONTRACT_ANALYSIS_PROMPT
)


class ContractAnalyzer:

    @staticmethod
    def analyze(
        document_type,
        text
    ):

        prompt = (
            CONTRACT_ANALYSIS_PROMPT
            .replace(
                "{document_type}",
                document_type
            )
            .replace(
                "{text}",
                text[:15000]
            )
        )

        response = (
            GeminiClient.generate(
                prompt
            )
        )

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        try:
            return json.loads(response)

        except Exception:

            return {
                "score": 50,
                "risk": "Unknown",
                "missing_clauses": [],
                "recommendations": []
            }