from app.schemas.movie import MovieResponse, MovieSearch, MovieCreate
from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.crud import movies


router = APIRouter(prefix="/search")


@router.get("/list", response_model=List[MovieResponse])
async def list_movies(db: Session = Depends(get_db), keyword: str | None = None):
    return movies.get_movies(db, keyword=keyword)


@router.post("/", response_model=List[MovieResponse])
async def movieResponse(movielist: List[MovieCreate], db: Session = Depends(get_db)):

    return movies.response_movies(db=db, responses=movielist)
