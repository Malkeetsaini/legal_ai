import uuid

from app.rag.chunker import (
    DocumentChunker
)

from app.rag.embeddings import (
    EmbeddingService
)

from app.rag.chroma_service import (
    ChromaService
)


class IndexingService:

    @staticmethod
    def index_document(
        document_id,
        text
    ):

        chunks = (
            DocumentChunker.chunk(
                text
            )
        )

        embeddings = (
            EmbeddingService.generate(
                chunks
            )
        )

        ids = []

        metadata = []

        for index, chunk in enumerate(chunks):

            ids.append(
                str(uuid.uuid4())
            )

            metadata.append(
                {
                    "document_id":
                    str(document_id),

                    "chunk_index":
                    index
                }
            )

        ChromaService.add_documents(
            ids,
            chunks,
            embeddings,
            metadata
        )