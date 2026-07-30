from pydantic import BaseModel

from app.models.retrieved_chunk import RetrievedChunk
from app.models.source import Source


class ChatResponse(BaseModel):

    question: str

    answer: str

    retrieved_chunks: list[RetrievedChunk]
    sources: list[Source]