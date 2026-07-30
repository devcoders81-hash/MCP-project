from collections import defaultdict

from app.models.retrieved_chunk import RetrievedChunk
from app.services.vector_store_service import VectorStoreService
from app.services.bm25_service import BM25Service
from app.services.embedding_service import EmbeddingService
from app.services.reranker_service import RerankerService


class HybridService:

    def __init__(self):

        self.vector_store = VectorStoreService()

        self.embedding_service = EmbeddingService()

        self.bm25_service = BM25Service()

        self.reranker = RerankerService()

    def retrieve(
            self,
            question: str,
            top_k: int = 5,
            document_name: str |None = None,
    ) -> list[RetrievedChunk]:

        # -----------------------------
        # Vector Search
        # -----------------------------

        query_embedding = self.embedding_service.generate_query_embedding(
            question
        )

        vector_results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=20,
            document_name=document_name,
        )

        # -----------------------------
        # BM25 Search
        # -----------------------------

        bm25_results = self.bm25_service.search(
            question=question,
            top_k=20,
            document_name=document_name
        )

        # -----------------------------
        # Reciprocal Rank Fusion
        # -----------------------------

        fused = self.rrf(
            vector_results,
            bm25_results,
        )

        # -----------------------------
        # Cross Encoder
        # -----------------------------

        reranked = self.reranker.rerank(
            question=question,
            chunks=fused,
            top_k=top_k,
        )

        return reranked
    @staticmethod
    def make_key(chunk: RetrievedChunk):

        return (

            chunk.document_name,

            chunk.page_number,

            chunk.chunk_index,
        )
    def rrf(

            self,

            vector_results: list[RetrievedChunk],

            bm25_results: list[RetrievedChunk],

            k: int = 60,

    ) -> list[RetrievedChunk]:

        scores = defaultdict(float)

        chunk_map = {}

        # -------------------------
        # Vector Search Score
        # -------------------------

        for rank, chunk in enumerate(

                vector_results,

                start=1,

        ):

            key = self.make_key(chunk)

            scores[key] += 1 / (k + rank)

            chunk_map[key] = chunk

        # -------------------------
        # BM25 Score
        # -------------------------

        for rank, chunk in enumerate(

                bm25_results,

                start=1,

        ):

            key = self.make_key(chunk)

            scores[key] += 1 / (k + rank)

            chunk_map[key] = chunk

        ranked = sorted(

            scores.items(),

            key=lambda x: x[1],

            reverse=True,

        )

        results = []

        for key, score in ranked:

            chunk = chunk_map[key]

            chunk.vector_score = score

            results.append(chunk)

        return results