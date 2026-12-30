from datetime import timedelta
from fastapi import APIRouter, HTTPException, Depends, Security
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, HTTPBearer, HTTPAuthorizationCredentials
from src.model.user import User
from  src.config import config
from src.error import Missing, Duplicate
import src.service.user as service
import src.data.profile as Profile
from src.data.post import Post

# Improved security, thanks to https://medium.com/@hitorunajp/bearer-token-authentication-0bade60aa2cb
security = HTTPBearer() 
def verify_token2(credentials: HTTPAuthorizationCredentials = Security(security)) -> User:
    token = credentials.credentials
    if not service.verify_token(token):
        raise HTTPException(status_code=401, detail="Invalid or missing token")
    return service.decodeToken(token);

def verify_post_ownership(post: Post, userName: str) -> bool:
    profile = Profile.readByName(userName)
    return post.profile_id == profile.id

def verify_posts_ownership(posts: list[Post], userName: str) -> bool:
    profile = Profile.readByName(userName)
    return all(posts, lambda x: x.profile_id == profile.id) 