from src.data.session import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from src.error import Missing
from src.model.post import Post, PostStatus
from src.model.recommendations import Recommendations
import src.service.book as Book 
from src.data import post as data
from src.service.recommendation import Recommendation


def read_all(session : Session = Depends(get_db)) -> list[Post]:
  return data.read_all(session)

def read_by_status_or_book_or_user(status: PostStatus | None = None, book_id: int | None = None, userName: str | None= None , session : Session = Depends(get_db)) -> list[Post]:
    return data.read_by_status_or_book_or_user(status, book_id,userName, session=session)

def read_one(id, session : Session = Depends(get_db)) -> Post:
  return data.read_one(id, session)


def create(item: Post, session : Session = Depends(get_db)) -> Post | None:
  book = Book.read_one(item.book_id, session);
  if(not book):
    raise Missing(f"Book with id{item.book_id} was not found.")
  if(item.title is None or item.title == ""):
    item.title = f"I am selling {book.title}."
  return data.create(item, session)



def update(id, item: Post, session : Session = Depends(get_db)) -> None:
  return data.update(id, item, session)


def delete(id, session : Session = Depends(get_db)) -> None:
  return data.delete(id, session)

def visit(id: int, userName: str, session : Session = Depends(get_db)) -> list[Post]:
    thePost = read_one(id, session)
    Book.visit(thePost.book_id, userName, session)
    feed = recommendPosts(thePost.book_id, session)
    return feed

def recommendPosts( id, session : Session = Depends(get_db)) ->list[Post]:
    """ Retrieve recommended posts based on the markov chain. """
    recommendation = Recommendation()
    books = recommendation.recommend(id)
    res: list[Post] = []
    for book in books:
      posts = read_by_status_or_book_or_user(PostStatus.AVAILABLE, book.id, session=session) # find the first post availlable of this book
      if(posts.count != 0): res.append(posts[0]) # Just the first, it is possible ordering them by priority based on distance...
    
    return res
