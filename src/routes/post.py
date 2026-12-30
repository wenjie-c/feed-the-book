from src.error import Unauthorized
from src.model.recommendations import Recommendations
from src.data.session import get_db
from sqlalchemy.orm import Session
from src.middleware.auth import verify_post_ownership
from fastapi import APIRouter, HTTPException, Depends, Response
from  src.config import config
from src.error import Missing, Duplicate
import src.service.post as service
import src.service.profile as Profile
from src.routes.auth import verify_token
from src.middleware.auth import verify_token2
from src.model.post import Post #  the order of the factors does alter the product


router = APIRouter(prefix= "/post")

@router.get("/all")
async def read_all(session : Session = Depends(get_db)) -> list[Post]:
  try:
    res = service.read_all(session)
    return res
  except Exception as exc:
    raise HTTPException(status_code=404, detail=exc.msg)


@router.get("/")
async def read_one(id, session : Session = Depends(get_db)) -> Post:
  try:
    return service.read_one(id,session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)

@router.get("/me")
async def read_my_posts(user = Depends(verify_token2), session : Session = Depends(get_db)) -> list[Post]:
  try:
    print(f"Finding: {user}")
    res: list[Post] = service.read_by_status_or_book_or_user(userName=user, session=session)
    return res
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)

@router.post("/")
async def create(data:Post, user = Depends(verify_token2), session : Session = Depends(get_db)) -> None:
  try:

    profile = Profile.findProfile(user, session)
    data.profile_id = profile.id
    return service.create(data,session)
  except Duplicate as exc:
    raise HTTPException(status_code=409, detail=exc.msg)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)


@router.patch("/")
async def update(id ,data:Post, user = Depends(verify_token2), session : Session = Depends(get_db)) -> Post:
  try:
    if(not verify_post_ownership(data, user.name)):
      raise Missing(f"The post {data.title} is not yours!")
    return service.update(id, data,session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)


@router.delete("/")
async def delete(id, user = Depends(verify_token2), session : Session = Depends(get_db)) -> None:
  try:
    post = service.read_one(id,session)
    if(not verify_post_ownership(post, user.name)):
      raise Missing(f"The post {post.title} is not yours!")
    return service.delete(id,session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)

@router.get("/visit")
async def visit(id: int, verify = Depends(verify_token2), session : Session = Depends(get_db)) ->list[Post]: # Book's id
  try:
    data = service.visit(id, verify, session)
    return data
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)
  except Unauthorized as exc:
    raise HTTPException(status_code=401, detail=exc.msg)