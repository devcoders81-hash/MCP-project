from pydantic import BaseModel


class Source(BaseModel):

    document: str

    page: int