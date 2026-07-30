from sentence_transformers import CrossEncoder

from app.models.retrieved_chunk import RetrievedChunk
from app.config.Settings import settings


class RerankerService:
    _instance = None
    _model = None
    def __new__(cls):
        if not cls._instance:
            cls._instance = super(RerankerService, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if self.__class__._model is None:
            print("Loading Cross Encoder...")

            self.__class__._model  = CrossEncoder(
                settings.CROSS_ENCODER_MODEL
            )

            print("Cross Encoder Loaded.")

    def rerank(
        self,
        question: str,
        chunks: list[RetrievedChunk],
        top_k: int = 5,
    ) -> list[RetrievedChunk]:

        if not chunks:
            return []

        pairs = [
            (question, chunk.content)
            for chunk in chunks
        ]

        scores = self.__class__._model.predict(pairs)

        for chunk, score in zip(chunks, scores):
            chunk.similarity_score = float(score)

        chunks.sort(
            key=lambda x: x.similarity_score,
            reverse=True,
        )

        return chunks[:top_k]