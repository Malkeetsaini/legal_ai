import chromadb

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="legal_documents"
)


class ChromaService:

    @staticmethod
    def add_documents(
        ids,
        texts,
        embeddings,
        metadatas
    ):

        collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings.tolist(),
            metadatas=metadatas
        )

    @staticmethod
    def search(
        query_embedding,
        top_k=20
    ):

        return collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=top_k
        )