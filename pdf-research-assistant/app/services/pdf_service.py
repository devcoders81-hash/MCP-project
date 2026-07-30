from pathlib import Path
import shutil

import fitz

from app.config.Settings import settings
from app.models.document import DocumentMetadata
from app.models.response import PDFResponse
from app.services.bm25_service import BM25Service
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.utils.exception import (
    FileSizeExceededException,
    InvalidPDFException,
)
from app.utils.file_utils import (
    calculate_file_hash,
    create_directory,
)


class PDFService:

    def __init__(self):

        create_directory(settings.STORAGE_PATH)

        self.chunk_service = ChunkService()
        self.embedding_service = EmbeddingService()
        self.vector_store_service = VectorStoreService()
        self.bm25_service = BM25Service()

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def validate_pdf(
        self,
        pdf_path: Path,
    ):

        if not pdf_path.exists():
            raise FileNotFoundError(
                f"{pdf_path} does not exist."
            )

        if pdf_path.suffix.lower() != ".pdf":
            raise InvalidPDFException(
                "Only PDF files are allowed."
            )

        size_mb = pdf_path.stat().st_size / (
                1024 * 1024
        )

        if size_mb > settings.MAX_FILE_SIZE_MB:
            raise FileSizeExceededException(
                f"PDF exceeds {settings.MAX_FILE_SIZE_MB} MB."
            )

    # --------------------------------------------------
    # Save PDF
    # --------------------------------------------------

    def save_pdf(
        self,
        pdf_path: Path,
        original_filename: str | None = None,
    ) -> Path:

        filename = original_filename or pdf_path.name

        destination = (
                settings.STORAGE_PATH / filename
        )

        shutil.copy2(
            pdf_path,
            destination,
        )

        return destination

    # --------------------------------------------------
    # Metadata
    # --------------------------------------------------

    def extract_metadata(
        self,
        pdf: fitz.Document,
        file_path: Path,
    ) -> DocumentMetadata:

        metadata = pdf.metadata

        return DocumentMetadata(

            file_name=file_path.name,

            file_size=file_path.stat().st_size,

            page_count=pdf.page_count,

            title=metadata.get("title"),

            author=metadata.get("author"),

            creator=metadata.get("creator"),

            producer=metadata.get("producer"),
        )

    # --------------------------------------------------
    # Extract Text
    # --------------------------------------------------

    def extract_text(
        self,
        pdf: fitz.Document,
    ) -> list[str]:

        return [

            page.get_text()

            for page in pdf

        ]

    # --------------------------------------------------
    # Ingest PDF
    # --------------------------------------------------

    def ingest_pdf(
        self,
        pdf_path: Path,
        original_filename: str | None = None,
    ) -> PDFResponse:

        # Validate
        self.validate_pdf(pdf_path)

        # Calculate Hash
        file_hash = calculate_file_hash(pdf_path)

        # Duplicate Check
        if self.vector_store_service.document_exists(
                file_hash
        ):

            return PDFResponse(

                metadata=None,

                pages=[],

                chunks=[],

                embeddings=[],

                message="Document already indexed.",

            )

        # Save PDF
        saved_pdf = self.save_pdf(
            pdf_path,
            original_filename,
        )

        try:

            with fitz.open(saved_pdf) as pdf:

                # Metadata
                metadata = self.extract_metadata(
                    pdf,
                    saved_pdf,
                )

                # Text Extraction
                pages = self.extract_text(
                    pdf
                )

                # Chunking
                chunks = (
                    self.chunk_service.split_document(
                        doc_name=metadata.file_name,
                        pages=pages,
                    )
                )

                # Embeddings
                embeddings = (
                    self.embedding_service.generate_embeddings(
                        chunks=chunks,
                        document_hash=file_hash,
                    )
                )

                # Store into Chroma
                self.vector_store_service.add_embeddings(
                    embeddings
                )

            # Rebuild BM25
            self.bm25_service.build_index()

            return PDFResponse(

                metadata=metadata,

                pages=pages,

                chunks=chunks,

                embeddings=embeddings,

                message="Document indexed successfully.",

            )

        except Exception:

            # Rollback uploaded file
            if saved_pdf.exists():
                saved_pdf.unlink()

            raise