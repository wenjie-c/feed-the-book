from src.data.session import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from collections import UserString
from src.model.profile import Profile, Post
import src.data.profile as data

def read_all(session : Session = Depends(get_db)) -> list[Profile]:
  return data.read_all(session)


def read_one(id, session : Session = Depends(get_db)) -> Profile:
  return data.read_one(id,session)


def create(item: Profile, session : Session = Depends(get_db)) -> Profile | None:
  return data.create(item, session)


def update(id, item: Profile, session : Session = Depends(get_db)) -> None:
  return data.update(id, item, session)


def delete(id, session : Session = Depends(get_db)) -> None:
  return data.delete(id,session)

def findProfile(userName: str, session : Session = Depends(get_db)) -> Profile:
  return data.readByName(userName, session)

def read_posts(id: int, session : Session = Depends(get_db)) -> list[Post]:
  return data.read_posts(id, session)
