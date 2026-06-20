from app.services.llm.gemini_client import (
    GeminiClient
)

from app.services.llm.prompts import (
    QA_PROMPT
)

from app.rag.retriever import (
    Retriever
)

from app.rag.reranker import (
    Reranker
)


class QAService:

    @staticmethod
    def ask(
        question
    ):

        results = (
            Retriever.retrieve(
                question
            )
        )

        documents = (
            results["documents"][0]
        )

        if not documents:
            return {
                "answer": "No relevant document found.",
                "sources": []
            }

        ranked = (
            Reranker.rerank(
                question,
                documents
            )
        )

        context = "\n\n".join(
            [
                doc
                for doc, score
                in ranked
            ]
        )

        prompt = (
            QA_PROMPT
            .replace(
                "{context}",
                context
            )
            .replace(
                "{question}",
                question
            )
        )

        answer = (
            GeminiClient.generate(
                prompt
            )
        )

        return {
            "answer": answer,
            "sources": ranked
        }