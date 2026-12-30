from src.model.book import Book, Post
from pydantic import BaseModel

# It is a read and return only model, it doiesn't have a database equivalent
class Recommendations(BaseModel):
  input: int | None
  next: list[Book] | None # only 3, for examples