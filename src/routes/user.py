from src.data.session import get_db
from sqlalchemy.orm import Session
from fastapi import Response
from datetime import timedelta
import os
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from src.model.user import User
from  src.config import config
from src.error import Missing, Duplicate
import src.service.profile as ProfileService
from src.model.profile import Profile

if config["UNIT_TEST"]:
    from src.fake import user as service
else:
    from src.service import user as service

ACCESS_TOKEN_EXPIRE_MINUTES = 30

router = APIRouter(prefix= "/user")

""" oauth2_dep = OAuth2PasswordBearer(tokenUrl="token")

def unauthed():
    raise HTTPException(
        status_code=401,
        detail="Incorrect username or password",
        headers={"WWW-Authenticate":"Bearer"},
    )

@router.post("/token")
async def create_access_token(
    form_data: OAuth2PasswordRequestForm = Depends()
):
    user = service.auth_user(form_data.username, form_data.password)
    if not user:
        unauthed()
    expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = service.create_access_token(
        data={"sub":user.name}, expires=expires
    )
    return {"access_token":access_token, "token_type":"bearer"}

@router.get("/token")
def get_access_token(token: str = Depends(oauth2_dep)) -> dict:
    return {"token":token} """

@router.get("/")
async def read_all(session : Session = Depends(get_db)) ->list[User]:
    return service.read_all(session)

@router.get("/{name}")
async def read_one(name, session : Session = Depends(get_db)) -> User:
    try:
        return service.read_one(name, session)
    except Missing as exc:
        raise HTTPException(status_code=404, detail=exc.msg)

@router.post("/signUp")
async def sign_up(user: User, session : Session = Depends(get_db)):
    try:
        
        ProfileService.create(Profile(userName=user.name, previousBook=0, currentBook=0,posts=[]),session)
        return service.create(user, session)
    except Duplicate as exc:
        raise HTTPException(status_code=409, detail=exc.msg)

@router.post("/")
async def create(user: User, session : Session = Depends(get_db)):
    try:
        return service.create(user, session)
    except Duplicate as exc:
        raise HTTPException(status_code=409, detail=exc.msg)

@router.patch("/")
async def update(name: str, user: User, session : Session = Depends(get_db)) -> User:
    try:
        return service.update(name, user,session)
    except Missing as exc:
        raise HTTPException(status_code=404, detail=exc.msg)

@router.delete("/{name}")
async def delete(name : str, session : Session = Depends(get_db)) -> None:
    try:
        return service.delete(name,session)
    except Missing as exc:
        raise HTTPException(status_code=404,detail=exc.msg)
        




