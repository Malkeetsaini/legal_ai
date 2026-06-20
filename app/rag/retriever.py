from app.rag.embeddings import (
    EmbeddingService
)

from app.rag.chroma_service import (
    ChromaService
)


class Retriever:

    @staticmethod
    def retrieve(
        question
    ):

        query_embedding = (
            EmbeddingService.generate(
                [question]
            )[0]
        )

        return (
            ChromaService.search(
                query_embedding,
                top_k=10
            )
        )