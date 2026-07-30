from sentence_transformers import SentenceTransformer
import torch

from app.config.Settings import settings
from app.models.chunk import Chunk
from app.models.embeddings import ChunkEmbedding


class EmbeddingService:

    _model = None

    def __init__(self):

        if EmbeddingService._model is None:

            device = (
                "cuda"
                if torch.cuda.is_available()
                else "cpu"
            )

            print(
                f"Loading embedding model on {device}..."
            )

            EmbeddingService._model = SentenceTransformer(
                settings.EMBEDDING_MODEL,
                device=device,
            )

            print("Embedding model loaded.")

    @property
    def model(self):
        return EmbeddingService._model

    # --------------------------------------------------
    # Internal Encode
    # --------------------------------------------------

    def _encode(
        self,
        texts: str | list[str],
    ):

        return self.model.encode(
            texts,
            batch_size=settings.EMBEDDING_BATCH_SIZE,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

    # --------------------------------------------------
    # Single Embedding
    # --------------------------------------------------

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:

        return self._encode(text).tolist()

    # --------------------------------------------------
    # Batch Embeddings
    # --------------------------------------------------

    def generate_embeddings(
        self,
        chunks: list[Chunk],
        document_hash: str,
    ) -> list[ChunkEmbedding]:

        texts = [
            chunk.content
            for chunk in chunks
        ]

        vectors = self._encode(texts)

        embeddings = []

        for chunk, vector in zip(
            chunks,
            vectors,
        ):

            embeddings.append(

                ChunkEmbedding(

                    chunk_id=chunk.chunk_id,

                    document_name=chunk.document_name,

                    document_hash=document_hash,

                    page_number=chunk.page_number,

                    chunk_index=chunk.chunk_index,

                    content=chunk.content,

                    embedding=vector.tolist(),

                )

            )

        return embeddings

    # --------------------------------------------------
    # Query Embedding
    # --------------------------------------------------

    def generate_query_embedding(
        self,
        question: str,
    ) -> list[float]:

        query = (
            "Represent this sentence for searching "
            f"relevant passages: {question}"
        )

        return self._encode(query).tolist()