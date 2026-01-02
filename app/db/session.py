from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import DB_URL


if DB_URL is not None:
    engine = create_engine(DB_URL)
else:
    raise ValueError("DATABASE_URL 환경 변수가 설정되지 않았습니다.")


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db

    finally:
        db.close()
