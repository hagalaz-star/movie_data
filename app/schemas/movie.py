from pydantic import BaseModel


class MovieBase(BaseModel):
    title: str
    story: str
    year: int
    genre: list[str]


class MovieCreate(MovieBase):
    # 생성 시 사용할 스키마
    pass


class MovieResponse(MovieBase):
    # DB 조회 시 사용할 스키마
    id: int

    class Config:
        # ORM 모델을 Pydantic 모델로 자동 변환
        orm_mode = True


class MovieSearch(BaseModel):
    key_word: str
