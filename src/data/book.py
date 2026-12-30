from src.data.session import Book, Post
from src.data.session import engine
from anyio import Path
from src.routes import auth
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
from src.data.session import  session
from src.error import Missing, Duplicate
from src.model.book import Book as Model






""" if(not Path("app.db").exists()):
    Book.__table__.create(engine) """

def read_one(id, db: Session) -> Book:
  # db: Session = session()
  res = db.query(Book).filter(
  Book.id == id
  ).first()
  # db.close()
  if(not res):
    raise Missing(f"Book with id: {id} not found!")
  return res

def read(offset, size, db:Session):
  #db: session = session()
  query = db.query(Book)
  if size:
    query = query.limit(size)
  if offset:
    query = query.offset(offset * size)
  return query

def read_all(db: Session = session()) -> list[Book]:
  #db: Session = session()
  res = db.query(Book).all()
  #db.close()
  return res

def create(data: Model, db:Session) -> Book | None:
  # db: Session = session()
  try:
    res = db.add(Book(**data.model_dump()))
    db.commit()
    return res
  except:
    return Duplicate(f"Model with id: {data.id} already exists!")
  """ finally:
    db.close() """


def update(id ,data:Book, db:Session) -> Book:
  # db: Session = session()
  res = db.query(Book).filter(
    Book.id == data.id
  ).first()
  if res:
    res.id = data.id,
    res.title = data.title,
    res.isbn = data.isbn,
    res.author = data.author
    db.commit()
  else:
    # db.close()
    raise Missing(f"Model {id} not found.")
  # db.close()


def delete(id, db:Session) -> None:
  # db: Session = session()
  res = db.query(Book).filter(
    Book.id == id
  ).first()
  if(res):
    db.delete(res)
    db.commit()
  else:
    #db.close()
    raise Missing(f"Model {id} not found.")
  #db.close()

def read_posts(id, db:Session) -> list[Post]:
  # db: Session = session()
  res = db.query(Book).filter(
  Book.id == id
  ).first()
  # db.close()
  return res.posts
