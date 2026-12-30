from pydantic import ConfigDict
from pydantic import BaseModel, Field
from src.model.post import Post
from typing import List


class Book(BaseModel):
    id: int | None = None
    title: str
    isbn: str  # isbn-13
    # authors: str  # If we want to modelate a n..n relationship ...
    author: str
    # model_config = ConfigDict(from_attributes=True)
    posts: List[Post] = []
