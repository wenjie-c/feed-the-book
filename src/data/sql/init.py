from sqlalchemy.ext.declarative import declarative_base
import os
from pathlib import Path
from sqlite3 import connect, Connection, Cursor, IntegrityError
from src.config import config

conn: Connection | None = None
curs: Cursor | None = None

def get_db(name: str | None = None, reset : bool = False):
    global conn, curs
    if conn:
        if not reset:
            return
        conn = None
    if not name:
        name = os.getenv("DB_FILE")
        top_dir = Path(__file__).resolve().parents[1] # repo top
        db_dir = top_dir / "db"
        db_name = "test.db"
        db_path = str(db_dir / db_name)
        name = os.getenv("DB_FILE", db_path)
    conn = connect(name,check_same_thread=False)
    curs = conn.cursor()

Base = declarative_base()
class User(Base):
    name = Column(String, primary_key=True)
    password = Column(String)

get_db()

