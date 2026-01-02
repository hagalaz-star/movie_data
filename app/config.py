# 환경 변수 같은 OS 기능을 쓰려고 불러옵니다.
import os

#  경로를 다룰 때 편한 Path 클래스를 씁니다.
from pathlib import Path

# .env 파일 내용을 환경 변수로 읽어옵니다.
from dotenv import load_dotenv

BaseDir = Path(__file__).resolve().parent
load_dotenv(BaseDir / ".env")

DB_URL: str | None = os.getenv("DATABASE_URL")

TMDB_KEY: str | None = os.getenv("TMDB_API_KEY")
