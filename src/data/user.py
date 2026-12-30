from src.data.session import engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
import src.data.session
from src.data.session import  session, get_db
from pathlib import Path
from src.model.user import User
from src.error import Missing, Duplicate

""" 
if(not Path("app.db").exists()):
    init_db()
    User.__table__.create(engine) """



def read_one(name: str, db:Session) -> User:
    #db: Session = session()
    res = db.query(src.data.session.User).filter(
        src.data.session.User.name==name
    ).first()
    #db.close()
    return res

def read_all(db:Session) -> list[User]:
    #db: Session = session()
    res = db.query(src.data.session.User).all()
    #db.close()
    return res

def create(user: User, db:Session) -> User | None:
    #db: Session = session()
    try:
        db.add(src.data.session.User(**user.model_dump()))
        db.commit()
    except:
        return Duplicate(f"User with name: {user.name} already exists!")
    """ finally:
        db.close() """
    

def update(name: str, user: User, db:Session)->User:
    #db: Session = session()
    db_user = db.query(User).filter(
        User.name == name).first() # buscamos si existee el producto
    if db_user:
        db_user.name = user.name
        db_user.password = user.password
        db.commit()
    else:
        #db.close()
        raise Missing(f"Model {name} not found.")
    #db.close()

def delete(name: str, db:Session)->None:
    #db: Session = session()
    db_user = db.query(User).filter(
        User.name== name).first() # buscamos si existee el producto
    if(db_user):
        db.delete(db_user)
        db.commit()
    else:
        #db.close()
        raise Missing(f"Model {name} not found.")
    #db.close()