import pickle
from pathlib import Path

from rank_bm25 import BM25Okapi

from app.config.Settings import settings
from app.models.chunk import Chunk
from app.models.retrieved_chunk import RetrievedChunk
from app.services.vector_store_service import VectorStoreService


class BM25Service:

    def __init__(self):

        self.index_path = settings.STORAGE_PATH / "bm25.pkl"
        self.vector_store = VectorStoreService()
        self.tokenized_docs = []
        self.documents = []
        self.metadatas = []
        self.bm25 = None

    def build_index(self):

        results = self.vector_store.collection.get(
            include=["documents", "metadatas"]
        )

        self.documents = results["documents"]

        self.metadatas = results["metadatas"]

        if len(self.documents) == 0:
            self.bm25 = None

            return

        tokenized_docs = [

            doc.lower().split()

            for doc in self.documents
        ]

        self.bm25 = BM25Okapi(tokenized_docs)

        print(f"BM25 indexed {len(self.documents)} chunks.")

    def load(self):

        if not self.index_path.exists():

            return

        with open(
            self.index_path,
            "rb"
        ) as file:

            self.bm25, self.documents = pickle.load(file)

    def search(
            self,
            question: str,
            top_k: int = 10,
            document_name=None,
    ) -> list[RetrievedChunk]:

        if self.bm25 is None:

            self.build_index()

            if self.bm25 is None:
                return []

        tokens = question.lower().split()

        scores = self.bm25.get_scores(tokens)
        filtered = []

        for score, document, metadata in zip(
                scores,
                self.documents,
                self.metadatas,
        ):

            if (
                    document_name is None
                    or metadata["document_name"] == document_name
            ):
                filtered.append(
                    (
                        score,
                        document,
                        metadata,
                    )
                )

        ranked = sorted(
            filtered,
            key=lambda x: x[0],
            reverse=True,
        )

        # ranked = sorted(
        #
        #     zip(
        #         scores,
        #         self.documents,
        #         self.metadatas,
        #     ),
        #
        #     key=lambda x: x[0],
        #
        #     reverse=True,
        # )

        results = []

        for score, document, metadata in ranked[:top_k]:
            results.append(

                RetrievedChunk(

                    content=document,

                    document_name=metadata["document_name"],

                    page_number=metadata["page_number"],

                    chunk_index=metadata["chunk_index"],

                    similarity_score=float(score),
                )

            )

        return results