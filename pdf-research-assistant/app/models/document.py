from pydantic import BaseModel


class DocumentMetadata(BaseModel):

    file_name: str

    file_size: int

    page_count: int

    title: str | None = None

    author: str | None = None

    creator: str | None = None

    producer: str | None = None