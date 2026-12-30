from pydantic import BaseModel, ConfigDict
from src.model.post import Post
from typing import List


class Profile(BaseModel):
  # model_config = ConfigDict(from_attributes=True)
  id: int | None = None
  previousBook : int
  currentBook : int
  userName: str
  posts: List[Post] | None = None
  # etc, 