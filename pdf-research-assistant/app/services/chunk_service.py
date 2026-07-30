import uuid

from app.config.Settings import settings
from app.models.chunk import Chunk
from langchain_text_splitters import RecursiveCharacterTextSplitter
class ChunkService:
    def __init__(self):
        self.chunk_size=settings.CHUNK_SIZE
        self.chunk_overlap=settings.CHUNK_OVERLAP

    def clean_text(self,text:str)->str:
        return " ".join(text.split())

    def split_document(self,doc_name:str,pages:list[str])->list[Chunk]:
        chunks:list[Chunk]=[]
        for page_number,page_text in enumerate(pages,start=1):
            clean_text=self.clean_text(page_text)
            text_splitter=RecursiveCharacterTextSplitter(
                chunk_size=self.chunk_size,
                chunk_overlap=self.chunk_overlap,
                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    ""
                ]
            )
            page_chunks=text_splitter.split_text(clean_text)
            for chunk_index,chunk in enumerate(page_chunks):
                chunks.append(
                    Chunk(
                        chunk_id=str(uuid.uuid4()),
                        document_name=doc_name,
                        page_number=page_number,
                        chunk_index=chunk_index,
                        content=chunk,
                        token_count=len(chunk.split()),
                    )
                )
        return chunks


