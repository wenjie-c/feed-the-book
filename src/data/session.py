from email.policy import default
from src.model.post import PostStatus
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session, Mapped, relationship, mapped_column
from typing import List
from src.config import config

engine: Engine = create_engine(f"sqlite:///{config['DB_FILE']}")
session: Session = sessionmaker(autocommit=False, bind=engine)

def get_db():
 db = session()
 try:
  yield db
 finally:
  db.close()

Base = declarative_base()
class User(Base):
    __tablename__ = "User"
    name: Mapped[str] = mapped_column(primary_key=True)# Column(String, primary_key=True)
    password: Mapped[str] = mapped_column(String(255))
    profile: Mapped['Profile'] = relationship(back_populates="user") # 1..1 relationship

class Book(Base):
  __tablename__ = "Book"
  id: Mapped[int] = mapped_column(Integer, primary_key=True , autoincrement=True)
  title: Mapped[str] = mapped_column(String,)
  isbn: Mapped[str] = mapped_column(String,)
  author: Mapped[str] = mapped_column(String,)
  posts: Mapped[List["Post"]] = relationship(back_populates="book") # Lazy loaded, all posts that sell this book


# References https://docs.sqlalchemy.org/en/21/orm/basic_relationships.html and https://github.com/breatheco-de/content/blob/master/src/content/lesson/everything-you-need-to-start-using-sqlalchemy.md
class Profile(Base):
  __tablename__ = "Profile"
  id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  userName : Mapped[str] = mapped_column(ForeignKey("User.name"))
  user: Mapped['User'] = relationship(back_populates="profile")
  previousBook: Mapped[int] = mapped_column(Integer, default=0)
  currentBook: Mapped[int] = mapped_column(Integer, default=0)
  posts: Mapped[List["Post"]] = relationship(back_populates="profile")

class Post(Base):
  __tablename__ = "Post"
  id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  book_id: Mapped[int] = mapped_column(ForeignKey("Book.id"))
  profile_id: Mapped[int] = mapped_column(ForeignKey("Profile.id"))
  book: Mapped["Book"] = relationship(back_populates="posts")
  profile: Mapped["Profile"] = relationship(back_populates="posts")
  title: Mapped[str] = mapped_column(String(255))
  description: Mapped[str] = mapped_column(String(280)) 
  status: Mapped[PostStatus] = mapped_column(default=PostStatus.AVAILABLE)




