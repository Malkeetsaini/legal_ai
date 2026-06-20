import json

from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    DOCUMENT_CLASSIFICATION_PROMPT
)


class ClassificationService:

    @staticmethod
    def classify_document(
        text: str
    ):

        text = text[:10000]

        prompt = (
            DOCUMENT_CLASSIFICATION_PROMPT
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

        try:

            response = (
                response
                .replace(
                    "```json",
                    ""
                )
                .replace(
                    "```",
                    ""
                )
                .strip()
            )

            return json.loads(
                response
            )

        except Exception:

            return {
                "type": "Other"
            }