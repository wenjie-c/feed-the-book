from fastapi import APIRouter
from src.config import config

router = APIRouter()

@router.get("/marco", status_code=200)
async def marcoPolo():
    return "Polo"

@router.get("/version", status_code=200)
async def version():
    return {"VERSION":config["VERSION"]}
