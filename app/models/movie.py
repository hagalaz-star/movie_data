from sqlalchemy import Column, Integer, String, JSON
from app.db.base import Base


class Movies(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    story = Column(String)
    year = Column(Integer)
    genre = Column(JSON)
