from sqlalchemy import Column, Integer, String, Float, ForeignKey 
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session, Mapped, relationship, mapped_column
from src.data.session import  session, Profile, Post
from src.error import Missing, Duplicate
from src.model.profile import Profile as Model

def read_one(id, db:Session) -> Profile:
  #db: Session = session()
  res = db.query(Profile).filter(
  Profile.id == id
  ).first()
  #db.close()
  return res


def read_all(db:Session) -> list[Profile]:
  #db: Session = session()
  res = db.query(Profile).all()
  #db.close()
  return res


def create(data: Model,db:Session) -> Profile | None:
  #db: Session = session()
  try:
    db.add(Profile(**data.model_dump()))
    db.commit()
  except:
    return Duplicate(f"Model with id: {data.id} already exists!")
  """ finally:
    db.close() """


def update(id ,data:Profile, db:Session) -> Profile:
  #db: Session = session()
  res = db.query(Profile).filter(
    Profile.id == data.id
  ).first()
  if res:
    res.id = data.id
    res.previousBook = data.previousBook
    res.currentBook = data.currentBook
    res.userName = data.userName
    db.commit()
  else:
    #db.close()
    raise Missing(f"Model {id} not found.")
  #db.close()


def delete(id, db:Session) -> None:
  #db: Session = session()
  res = db.query(Profile).filter(
    Profile.id == id
  ).first()
  if(res):
    db.delete(res)
    db.commit()
  else:
    #db.close()
    raise Missing(f"Model {id} not found.")
  #db.close()

def readByName(userName: str, db:Session) -> Profile:
  #db: Session = session()
  try:
    res  = db.query(Profile).filter(
    Profile.userName == userName
    ).first()
    #db.close()
    return res
  except:
    raise Missing("Profile not found.")

def read_posts(id, db:Session) -> list[Post]:
  #db: Session = session()
  res = db.query(Profile).filter(
  Profile.id == id
  ).first()
  #db.close()
  return res.posts