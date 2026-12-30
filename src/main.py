from src.data.session import engine, User
from src.data.book import Book
from src.data.utils import init_db
from fastapi import FastAPI, Depends
from src.middleware.logger import logger
from src.middleware.benchmark import benchmark
from src.routes import marco, user, auth, book, post
from src.config import config
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from src.service.recommendation import Recommendation
from os import path

app = FastAPI()  # (dependencies=[Depends(logger)])
# app.add_middleware(logger)
# it works like a stack
if config["DEBUG"]:
    app.middleware("http")(benchmark)
app.middleware("http")(logger)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost","http://raspberrypi"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(marco.router)
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(book.router)
app.include_router(post.router)

# Static files
top = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=f"{top}/static", html=True), name="free")

if not Path(config["DB_FILE"]).exists():
    init_db()


recommendation = Recommendation() # Init the recommendation system

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("src.main:app", reload=True, host="0.0.0.0")
