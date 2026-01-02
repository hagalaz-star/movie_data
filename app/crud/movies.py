from sqlalchemy.orm import Session
from app.models.movie import Movies
from app.schemas.movie import MovieCreate
from typing import Iterable


def response_movies(db: Session, responses: Iterable[MovieCreate]):
    """영화 검색하고 나온 속성

    title: "바람과 함께 사라지다"
    story: "남부 조지아 주 타라 농장의 스칼렛 오하라는 ~~~"
    year: 1939
    genre: 드라마

    """
    # 데이터베이스 모델 인스턴스 생성

    db_movies = [Movies(**response.model_dump()) for response in responses]

    # 세션추가
    db.add_all(db_movies)
    # 변경사항 저장
    db.commit()
    # 저장된 데이터 새로고침
    for movie in db_movies:
        db.refresh(movie)

    return db_movies


def get_movies(db: Session, keyword: str | None = None) -> list[Movies]:
    query = db.query(Movies)

    if keyword:
        query = db.query(Movies).filter(Movies.title.contains(keyword))

    return query.all()
