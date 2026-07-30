from app.models.retrieved_chunk import RetrievedChunk
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService


class RetrievalService:

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.vector_store = VectorStoreService()

    def retrieve(
        self,
        question: str,
        top_k: int = 5,
        document_name: str | None = None,
    ) -> list[RetrievedChunk]:

        # Generate query embedding
        query_embedding = self.embedding_service.generate_query_embedding(
            question
        )

        # Vector search
        retrieved_chunks = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        # Optional filtering by document
        if document_name:

            retrieved_chunks = [
                chunk
                for chunk in retrieved_chunks
                if chunk.document_name == document_name
            ]

        # Remove duplicate chunks
        unique_chunks = []
        seen = set()

        for chunk in retrieved_chunks:

            if chunk.content not in seen:

                unique_chunks.append(chunk)

                seen.add(chunk.content)

        return unique_chunks