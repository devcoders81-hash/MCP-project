from sentence_transformers import SentenceTransformer

from app.config.Settings import settings
from app.models.chunk import Chunk
from app.models.embeddings import ChunkEmbedding


class EmbeddingService:
    _instance=None
    _model=None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmbeddingService, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if self.__class__._model is None:

            print("Loading embedding model...")

            self.__class__._model  = SentenceTransformer(
                settings.EMBEDDING_MODEL
            )

            print("Embedding model loaded.")

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:

        embedding = self.__class__._model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        return embedding.tolist()

    def generate_embeddings(
        self,
        chunks: list[Chunk],
            document_hash:str
    ) -> list[ChunkEmbedding]:

        embeddings = []

        for chunk in chunks:

            vector = self.generate_embedding(
                chunk.content
            )

            embeddings.append(

                ChunkEmbedding(

                    chunk_id=chunk.chunk_id,

                    document_name=chunk.document_name,

                    document_hash=document_hash,

                    page_number=chunk.page_number,

                    chunk_index=chunk.chunk_index,

                    content=chunk.content,

                    embedding=vector
                )

            )

        return embeddings

    def generate_query_embedding(
            self,
            question: str,
    ) -> list[float]:
        query = f"Represent this sentence for searching relevant passages: {question}"
        embedding = self.__class__._model.encode(
            query,
            normalize_embeddings=True,
            convert_to_numpy=True,
        )

        return embedding.tolist()