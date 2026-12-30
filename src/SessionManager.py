from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session 
from src.config import config

class SessionManager:
  _instance = None
  def __new__(cls, *args, **kwargs):
    if cls._instance is None:
      cls._instance = super().__new__(cls)
    return cls._instance
  def __init__(self):
    self.engine: Engine = create_engine(f"sqlite:///{config['DB_FILE']}")
    self.session: Session = sessionmaker(autocommit=False, bind=self.engine)

  def get_db(self):
    return self.session()

  def close(self):
    self.session.close()

  def getEngine(self):
    return self.engine