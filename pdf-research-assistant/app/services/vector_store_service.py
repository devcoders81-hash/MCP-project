from chromadb import PersistentClient
from app.config.Settings import settings
from app.models.embeddings import ChunkEmbedding
from app.models.retrieved_chunk import RetrievedChunk


class VectorStoreService:
    _client=None
    _collection = None
    def __init__(self):
        if VectorStoreService._client is None:

            VectorStoreService._client = PersistentClient(
                path=str(settings.CHROMA_PATH)
            )

            VectorStoreService._collection = VectorStoreService._client.get_or_create_collection(
                name=settings.COLLECTION_NAME,
                metadata={
                    "hnsw:space": "cosine"
                }
            )

    @property
    def collection(self):
        return VectorStoreService._collection

    def add_embeddings(
            self,
            embeddings: list[ChunkEmbedding],
    ):
        ids = []

        documents = []

        vectors = []

        metadata = []

        for item in embeddings:
            ids.append(item.chunk_id)

            documents.append(item.content)

            vectors.append(item.embedding)

            metadata.append(
                {
                    "document_name": item.document_name,
                    "document_hash": item.document_hash,
                    "page_number": item.page_number,
                    "chunk_index": item.chunk_index,
                }
            )

        VectorStoreService._collection.add(

            ids=ids,

            documents=documents,

            embeddings=vectors,

            metadatas=metadata,
        )

    def search(
            self,
            query_embedding: list[float],
            top_k: int = 5,
            document_name: str | None = None,
    ) -> list[RetrievedChunk]:

        if document_name:

            results = self.collection.query(

                query_embeddings=[query_embedding],

                n_results=top_k,

                where={
                    "document_name": document_name
                }

            )

        else:

            results = VectorStoreService._collection.query(

                query_embeddings=[query_embedding],

                n_results=top_k,

            )

        retrieved_chunks = []

        documents = results["documents"][0]

        metadatas = results["metadatas"][0]

        distances = results["distances"][0]

        for document, metadata, distance in zip(

                documents,

                metadatas,

                distances,

        ):
            similarity = 1 - distance

            retrieved_chunks.append(

                RetrievedChunk(

                    content=document,

                    document_name=metadata["document_name"],

                    page_number=metadata["page_number"],

                    chunk_index=metadata["chunk_index"],

                    similarity_score=round(similarity, 4),
                    rerank_score=0.0,
                    vector_score=0.0
                )

            )

        return retrieved_chunks

    def delete_document(
            self,
            document_name: str,
    ):
        VectorStoreService._collection.delete(
            where={
                "document_name": document_name
            }
        )

    def count(self):
        return VectorStoreService._collection.count()

    def document_exists(
            self,
            document_hash: str,
    ) -> bool:

        results = VectorStoreService._collection.get(

            where={
                "document_hash": document_hash
            }

        )

        return len(results["ids"]) > 0

    def get_all_chunks(self):

        results = VectorStoreService._collection.get()

        chunks = []

        for document, metadata in zip(
                results["documents"],
                results["metadatas"],
        ):
            chunks.append(

                RetrievedChunk(

                    content=document,

                    document_name=metadata["document_name"],

                    page_number=metadata["page_number"],

                    chunk_index=metadata["chunk_index"],

                    similarity_score=1.0,
                    rerank_score=0.0,
                    vector_score=0.0
                )

            )

        return chunks

    def total_documents(self):

        return len(

            set(

                metadata["document_name"]

                for metadata in VectorStoreService._collection.get()["metadatas"]

            )

        )