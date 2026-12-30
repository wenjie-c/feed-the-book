from sqlalchemy.orm import Session
from src.data.session import get_db
from datetime import timedelta
from fastapi import APIRouter, HTTPException, Depends, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, HTTPBearer, HTTPAuthorizationCredentials
from src.model.user import User
from  src.config import config
from src.error import Missing, Duplicate
import src.service.user as service

ACCESS_TOKEN_EXPIRE_MINUTES = 30

router = APIRouter()

oauth2_dep = OAuth2PasswordBearer(tokenUrl="token")

def unauthed():
    raise HTTPException(
        status_code=401,
        detail="Incorrect username or password",
        headers={"WWW-Authenticate":"Bearer"},
    )

@router.post("/token")
async def create_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(), session:Session = Depends(get_db)
):
    user = service.auth_user(form_data.username, form_data.password, session)
    if not user:
        unauthed()
    expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = service.create_access_token(
        data={"sub":user.name}, expires=expires
    )
    return {"access_token":access_token, "token_type":"bearer"}

@router.get("/token")
def get_access_token(token: str = Depends(oauth2_dep)) -> dict:
    return {"token":token}

async def verify_token(token: str)->bool:
    return service.verify_token(token)


