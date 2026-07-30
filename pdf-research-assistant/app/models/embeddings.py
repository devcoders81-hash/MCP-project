from pydantic import BaseModel


class ChunkEmbedding(BaseModel):

    chunk_id: str

    document_name: str

    document_hash:str

    page_number: int

    chunk_index: int

    content: str

    embedding: list[float]