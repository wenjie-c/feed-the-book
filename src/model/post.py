from pydantic import BaseModel, ConfigDict
from enum import Enum

class PostStatus(Enum):
    AVAILABLE = 1
    BORROWED = 2
    SOLD = 3
    UNAVAILABLE = 4

class Post(BaseModel):
  # model_config = ConfigDict(from_attributes=True)
  id: int | None = None
  book_id: int
  profile_id: int | None 
  title: str
  description: str
  status: PostStatus