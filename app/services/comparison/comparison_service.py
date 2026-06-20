import json

from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    DOCUMENT_COMPARISON_PROMPT
)


class ComparisonService:

    @staticmethod
    def compare(
        doc1_text,
        doc2_text
    ):

        prompt = (
            DOCUMENT_COMPARISON_PROMPT
            .replace(
                "{doc1}",
                doc1_text[:10000]
            )
            .replace(
                "{doc2}",
                doc2_text[:10000]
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
                "summary":
                "Unable to compare",
                "changes": [],
                "risk_level": "Unknown"
            }