from pydantic import BaseModel

from app.models.retrieved_chunk import RetrievedChunk


class ChatResponse(BaseModel):

    question: str

    answer: str

    retrieved_chunks: list[RetrievedChunk]

    sources: str = ""

    confidence_score: float = 0.0

    confidence_level: str = ""