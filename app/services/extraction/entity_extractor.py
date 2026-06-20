import json

from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    ENTITY_EXTRACTION_PROMPT
)


class EntityExtractor:

    @staticmethod
    def extract_entities(
        document_type: str,
        text: str
    ):

        text = text[:15000]

        prompt = (
            ENTITY_EXTRACTION_PROMPT
            .replace(
                "{document_type}",
                document_type
            )
            .replace(
                "{text}",
                text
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

            return json.loads(
                response
            )

        except Exception:

            return {
                "error":
                "Unable to parse response"
            }