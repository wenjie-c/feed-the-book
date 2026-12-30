from src.data.session import get_db
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends, Response
from src.model.book import Book
from  src.config import config
from src.error import Missing, Duplicate
from src.routes.auth import verify_token
from src.middleware.auth import verify_token2
import src.service.book as service 


router = APIRouter(prefix= "/book")


@router.get("/")
async def read_all(session: Session = Depends(get_db)) -> list[Book]:
  try:
    res = service.read_all(session)
    return res
  except Missing as exc:
    raise HTTPException(status_code=400, detail=exc.msg)



@router.get("/{id}")
def read_one(id: int, session: Session = Depends(get_db)) -> Book:
  try:
    return service.read_one(id,session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)


@router.post("/")
async def create(data:Book, session : Session = Depends(get_db)):
  try:
    return service.create(data, session)
  except Duplicate as exc:
    raise HTTPException(status_code=409, detail=exc.msg)


@router.patch("/")
async def update(id ,data:Book, session : Session = Depends(get_db)) -> Book:
  try:
    return service.update(id, data,session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)


@router.delete("/id")
async def delete(id, session : Session = Depends(get_db)) -> None:
  try:
    return service.delete(id, session)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)

""" # Retrieve books with pagination
@router.get("/visit/{id}", dependencies=[Depends(verify_token2)]) # TODO Finish this
async def visit(id: int, offset: int = 0, size: int = 3):
  try:
    return service.read(offset, size)
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)
     """
@router.get("/visit/{id}")
async def visit(id: int, verify = Depends(verify_token2), session : Session = Depends(get_db)): # Book's id
  try:
    data = service.visit(id, verify, session)
    return data
  except Missing as exc:
    raise HTTPException(status_code=404, detail=exc.msg)
