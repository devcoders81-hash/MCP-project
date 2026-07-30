from typing import Optional

from pydantic import BaseModel

from app.models.document import DocumentMetadata
from app.models.chunk import Chunk
from app.models.embeddings import ChunkEmbedding

class PDFResponse(BaseModel):

    metadata: Optional[DocumentMetadata]=None

    pages: list[str]
    message: str
    chunks: list[Chunk] = []
    embeddings: list[ChunkEmbedding] = []