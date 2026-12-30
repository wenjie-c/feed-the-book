from src.data.session import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
import os 
from jose import jwt, JWTError
from src.model.user import User
from src.error import Unauthorized
import src.service.profile as profile 
from src.model.profile import Profile

from passlib.context import CryptContext
from src.config import config
if config["UNIT_TEST"]:
    from src.fake import user as data
else:
    from src.data import user as data
ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain: str , hash: str) -> bool:
    if not config["UNIT_TEST"]: # Bypass hashing if it is unit test
        return pwd_context.verify(plain, hash)
    else:
        return plain == hash 

def get_hash(plain: str) -> str:
    return pwd_context.hash(plain)

def get_jwt_username(token: str) -> str | None:
    try:
        payload = jwt.decode(token, config["SECRET_KEY"], algorithms=[ALGORITHM])
        if not (username := payload.get("sub")):
            return None
    except jwt.JWTError:
        return None
    return username

def lookup_user(username: str, session:Session) -> User | None:
    if(user := data.read_one(username, session)):
        return user
    return None

def get_current_user(token: str) -> User | None:
    if not (username := get_jwt_username(token)):
        return None
    if(user := lookup_user(username)):
        return user
    return None

def auth_user(name: str, plain: str, session :Session) -> User | None:
    if not(user := lookup_user(name, session)):
        return None
    if not verify_password(plain, user.password):
        return None
    return user

def create_access_token(data: dict,
    expires: timedelta | None = None):
    src = data.copy()
    now = datetime.utcnow()
    if not expires:
        expires = timedelta(minutes=15)
    src.update({"exp":now + expires})
    encoded_jwt = jwt.encode(src, config["SECRET_KEY"],algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(data: str)->bool:
    """ verify jwt signature"""
    try:
        decoded_jwt = jwt.decode(data,key=config["SECRET_KEY"], algorithms=ALGORITHM)
        deltaTime = decoded_jwt.get('exp')
        if(datetime.utcnow() > datetime.fromtimestamp(deltaTime)): raise Unauthorized('Unauthorized: Token is expired. Please Log again.')
        return True
    except:
        raise Unauthorized('Signature expired')
    # TODO User name verification
    return False
    
def decodeToken(data: str)->User:
    return jwt.decode(data,key=config["SECRET_KEY"], algorithms=ALGORITHM)['sub']

# CRUD operations

def read_all(session : Session = Depends(get_db)) -> list[User]:
    return data.read_all(session)

def read_one(name,session : Session = Depends(get_db)) -> User:
    return data.read_one(name,session)

def create(user: User, session : Session = Depends(get_db)) -> User | None:
    user.password = get_hash(user.password)
    # I temporaly create the profile here
    # TODO A sign up function
    profile.create(Profile(userName=user.name,previousBook=0, currentBook=0), session)
    return data.create(user, session)

def update(name: str, user: User, session : Session = Depends(get_db)) -> User:
    return data.update(name, user, session)

def delete(name: str, session : Session = Depends(get_db))-> None:
    return data.delete(name, session)

