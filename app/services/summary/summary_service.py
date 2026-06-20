from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    DOCUMENT_SUMMARY_PROMPT
)


class SummaryService:

    @staticmethod
    def generate_summary(
        document_type: str,
        text: str
    ):

        text = text[:15000]

        prompt = (
            DOCUMENT_SUMMARY_PROMPT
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

        return response