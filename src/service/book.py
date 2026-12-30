from src.data.session import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from src.service import recommendation
from src.error import Missing
from src.model.book import Book, Post
from src.data import book as data
import src.service.profile as profile
from src.service.recommendation import Recommendation # The system
from src.model.recommendations import Recommendations # The model
from src.config import config
from copy import deepcopy # I want a deep copy, https://medium.com/@tonyeder11/how-to-clone-an-object-in-a-python-database-b6f0a7e6fc1e 




def read_all(session : Session = Depends(get_db)) -> list[Book]:
  res = data.read_all(session)
  if(config["DEBUG"] and len(res) == 0): raise Missing("There are no books.")
  return res


def read_one(id :int , session : Session = Depends(get_db)) -> Book:
  return data.read_one(id, session)


def create(item: Book, session : Session = Depends(get_db)) -> Book | None:
  return data.create(item, session)


def update(id :int , item: Book, session : Session = Depends(get_db)) -> None:
  return data.update(id, item, session)


def delete(id :int, session : Session = Depends(get_db)) -> None:
  return data.delete(id , session)

def read(offset, size, session : Session = Depends(get_db)):
  total = read_all(session)
  index = offset*size
  if((len(total) - index)<=-(size-1)): raise Missing("Offset out of bound!")
  cap = index+size
  cap = cap if cap < len(total) else len(total) # unnecessary
  chunk = total[index:cap]
  # TODO Recommendation System ordering

  return chunk

def visit(id: int, userName: str, session : Session = Depends(get_db)): # Book's id
  profileData = deepcopy(profile.findProfile(userName,session))
  # This function is related to book's relationship, idk if this is the best place to update profiles book states
  
  profileData.previousBook = profileData.currentBook
  profileData.currentBook = id
  recommendation = Recommendation()
  recommendation.visitBook(profileData.previousBook, profileData.currentBook)
  print(f'Transition from {profileData.previousBook} to {profileData.currentBook}')
  profile.update(profileData.id, profileData,session)
  
  possibilities = recommendation.recommend(id)
  for book in possibilities:
    print(book.posts)
  #output = Recommendations(input=id, next=possibilities)
  
  return possibilities

def read_posts(id: int, session : Session = Depends(get_db)) -> list[Post]:
  return data.read_posts(id, session)

