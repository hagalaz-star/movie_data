from pydantic import BaseModel


class Reviews(BaseModel):
    contents: str
    rating: int
