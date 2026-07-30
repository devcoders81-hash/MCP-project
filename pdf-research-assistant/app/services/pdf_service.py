from pathlib import Path
import shutil

import fitz

from app.config.Settings import settings
from app.models.document import DocumentMetadata
from app.models.response import PDFResponse
from app.utils.file_utils import create_directory
from app.utils.exception import (
    InvalidPDFException,
    FileSizeExceededException
)
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.utils.file_utils import calculate_file_hash
from app.services.bm25_service import BM25Service
from app.models.retrieved_chunk import RetrievedChunk


class PDFService:

    def __init__(self):

        create_directory(settings.STORAGE_PATH)
        self.chunk_service = ChunkService()
        self.embedding_service = EmbeddingService()
        self.vector_store_service = VectorStoreService()
        self.bm25_service = BM25Service()

    def validate_pdf(
        self,
        pdf_path: Path
    ):

        if pdf_path.suffix.lower() != ".pdf":
            raise InvalidPDFException(
                "Only PDF files are allowed."
            )

        size_mb = pdf_path.stat().st_size / (1024 * 1024)

        if size_mb > settings.MAX_FILE_SIZE_MB:
            raise FileSizeExceededException(
                "PDF exceeds maximum allowed size."
            )

    def save_pdf(
            self,
            pdf_path: Path,
            original_filename: str | None = None,
    ) -> Path:

        filename = original_filename or pdf_path.name

        destination = settings.STORAGE_PATH / filename

        shutil.copy2(
            pdf_path,
            destination,
        )

        return destination

    def extract_metadata(
        self,
        pdf: fitz.Document,
        file_path: Path
    ) -> DocumentMetadata:

        metadata = pdf.metadata

        return DocumentMetadata(

            file_name=file_path.name,

            file_size=file_path.stat().st_size,

            page_count=pdf.page_count,

            title=metadata.get("title"),

            author=metadata.get("author"),

            creator=metadata.get("creator"),

            producer=metadata.get("producer")
        )

    def extract_text(
        self,
        pdf: fitz.Document
    ) -> list[str]:

        pages = []

        for page in pdf:

            pages.append(
                page.get_text()
            )

        return pages

    def ingest_pdf(
            self,
            pdf_path: Path,
            original_filename: str | None = None,
    ) -> PDFResponse:

        # Validate PDF
        self.validate_pdf(pdf_path)

        # Calculate file hash
        file_hash = calculate_file_hash(pdf_path)

        # Skip duplicate document
        if self.vector_store_service.document_exists(file_hash):
            print("Document already indexed.")

            return PDFResponse(

                metadata=None,

                pages=[],

                chunks=[],

                embeddings=[],

                message="Document already exists."

            )

        # Save PDF
        saved_pdf = self.save_pdf(
            pdf_path,
            original_filename,
        )

        pdf = fitz.open(saved_pdf)

        # Metadata
        metadata = self.extract_metadata(
            pdf,
            saved_pdf
        )

        # Extract pages
        pages = self.extract_text(pdf)

        # Chunking
        chunks = self.chunk_service.split_document(
            doc_name=metadata.file_name,
            pages=pages,
        )

        # Embeddings
        embeddings = self.embedding_service.generate_embeddings(
            chunks=chunks,
            document_hash=file_hash,
        )

        # Store into Chroma
        self.vector_store_service.add_embeddings(
            embeddings=embeddings
        )

        # -------------------------
        # Build BM25
        # -------------------------

        bm25_chunks = []

        for chunk in chunks:
            bm25_chunks.append(

                RetrievedChunk(

                    content=chunk.content,

                    document_name=chunk.document_name,

                    page_number=chunk.page_number,

                    chunk_index=chunk.chunk_index,

                    similarity_score=1.0,
                    rerank_score=0.0,
                    vector_score=0.0

                )

            )

        BM25Service().build_index(

        )

        pdf.close()

        return PDFResponse(

            metadata=metadata,

            pages=pages,

            chunks=chunks,

            embeddings=embeddings,

            message="Document indexed successfully."

        )