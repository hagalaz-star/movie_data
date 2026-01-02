import asyncio
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.crud.movies import response_movies
from app.db.session import SessionLocal
from app.services.tmdb_client import process_movies


def init_db():

    db = SessionLocal()

    try:
        print("🎬 TMDB에서 영화 데이터 가져오는 중...")

        # Step 1: Service를 통해 외부 데이터 가져오기
        # 예: [{'title': 'Inception', ...}, {'title': 'Avatar', ...}]

        movies_data = asyncio.run(process_movies())

        print(f"📦 총 {len(movies_data)}개의 영화를 DB에 저장합니다...")

        response_movies(db=db, responses=movies_data)

        print("✅ 데이터 저장 완료!")

    except Exception as e:
        print(f"❌ 에러 발생: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    init_db()
