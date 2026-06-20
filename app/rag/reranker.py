from sentence_transformers import (
    CrossEncoder
)


class Reranker:

    model = CrossEncoder(
        "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )

    @classmethod
    def rerank(
        cls,
        question,
        documents
    ):

        pairs = [
            [question, doc]
            for doc in documents
        ]

        print("DOCUMENTS:", len(documents))
        print("PAIRS:", len(pairs))

        scores = (
            cls.model.predict(
                pairs
            )
        )

        ranked = list(
            zip(
                documents,
                scores
            )
        )

        ranked.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return ranked[:5]