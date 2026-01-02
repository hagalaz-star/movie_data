from fastapi import FastAPI
from app.routers import movies
from app.db.base import Base
from app.db.session import engine
from app.models.movie import Movies
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # 데이터베이스 테이블 생성
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(movies.router)
