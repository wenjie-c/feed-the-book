from src.data.session import get_db
from fastapi import Depends
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
from src.data.session import  session
from src.error import Missing, Duplicate
from src.model.post import Post as Model
from src.data.session import Post, PostStatus
import  src.data.profile as Profile
from  src.model.user import User





def read_one(id, db:Session) -> Post:
  #db: Session = session()
  try:
    res = db.query(Post).filter(
    Post.id == id
    ).first()
    #db.close()
    return res
  except:
    raise Missing(f"Post with id {id} not found.")

def read_by_status_or_book_or_user(status: PostStatus | None, book_id: int | None, user: str | None = None, session:Session = Depends(get_db)) -> list[Post]:
  #db: Session = session()
  res = session.query(Post);
  # Technically this is a responsability chain
  if(status):
    res = res.filter(Post.status == status)
  if(status):
    res = res.filter(Post.book_id == book_id)
  if(user):
    profile = Profile.readByName(user, session)
    """ print(f"Filtering per username {profile.userName}") """
    res = res.filter(Post.profile_id == profile.id)
  #db.close()
  return res.all()


def read_all(db:Session) -> list[Post]:
  #db: Session = session()
  res = db.query(Post).all()
  #db.close()
  return res


def create(data: Model,db:Session) -> Post | None:
  #db: Session = session()
  try:
    db.add(Post(**data.model_dump()))
    db.commit()
  except:
    return Duplicate(f"Model with id: {data.id} already exists!")
  """ finally:
    db.close() """


def update(id ,data:Post, db:Session) -> Post:
  #db: Session = session()
  res = db.query(Post).filter(
    Post.id == data.id
  ).first()
  if res:
    res.id = data.id
    db.commit()
  else:
    #db.close()
    raise Missing(f"Model {id} not found.")
  #db.close()


def delete(id, db:Session) -> None:
  #db: Session = session()
  res = db.query(Post).filter(
    Post.id == id
  ).first()
  if(res):
    db.delete(res)
    db.commit()
  else:
    #db.close()
    raise Missing(f"Model {id} not found.")
  #db.close()