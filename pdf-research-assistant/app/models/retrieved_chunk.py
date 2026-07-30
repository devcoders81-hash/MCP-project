from pydantic import BaseModel


class RetrievedChunk(BaseModel):

    content: str

    document_name: str

    page_number: int

    chunk_index: int

    similarity_score: float = 0.0

    vector_score: float = 0.0

    bm25_score: float = 0.0

    rerank_score: float = 0.0
    #rrf_score: float = 0.0