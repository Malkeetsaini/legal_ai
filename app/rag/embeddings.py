from sentence_transformers import (
    SentenceTransformer
)


class EmbeddingService:

    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    @classmethod
    def generate(
        cls,
        texts
    ):

        return cls.model.encode(
            texts,
            convert_to_numpy=True
        )