import json

from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    CLAUSE_EXTRACTION_PROMPT
)


class ClauseExtractionService:

    @staticmethod
    def extract(
        document_type,
        text
    ):

        prompt = (
            CLAUSE_EXTRACTION_PROMPT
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
            return {}