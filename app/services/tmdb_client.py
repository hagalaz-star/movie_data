from httpx import ASGITransport, AsyncClient
from app.config import TMDB_KEY
from app.schemas.movie import MovieCreate


BASE_URL = "https://api.themoviedb.org/3"


# db_url 키 있는지 없는지 확인
# v4 기준
# def auth_header():
#     if not TMDB_KEY:
#         raise RuntimeError("TMDB_API_KEY not set")

#     return {
#         "Authorization": f"Bearer {TMDB_KEY}",
#         "Accept": "application/json",
#     }


def auth_params(extra: dict | None = None) -> dict:
    if not TMDB_KEY:
        raise RuntimeError("TMDB_API_KEY not set")

    params = {"api_key": TMDB_KEY}
    if extra:
        params.update(extra)

    return params


async def fetch_discover_movies(page: int = 1) -> dict:
    async with AsyncClient(base_url=BASE_URL, timeout=10) as client:
        resp = await client.get(
            "/discover/movie", params=auth_params({"page": page, "language": "en-US"})
        )
        resp.raise_for_status()
        return resp.json()


async def fetch_genre_movies():
    async with AsyncClient(base_url=BASE_URL, timeout=10) as client:
        resp = await client.get(
            "/genre/movie/list", params=auth_params({"language": "en"})
        )

        resp.raise_for_status()
        return resp.json()


def map_tmdb_movie(tmdb_movie: dict, genre_map: dict[int, str]) -> MovieCreate:
    release_date = tmdb_movie.get("release_date") or ""
    year = int(release_date[:4]) if release_date else 0
    genre_ids = tmdb_movie.get("genre_ids") or []
    genre_list = [genre_map.get(g_id, "Unknown") for g_id in genre_ids]

    return MovieCreate(
        title=tmdb_movie.get("title", ""),
        story=tmdb_movie.get("overview", ""),
        year=year,
        genre=genre_list,
    )


async def process_movies():
    # 1. 영화 목록 데이터 가져오기
    # fetch_discover_movies()를 호출해서 데이터를 받아옴.
    discover_resp = await fetch_discover_movies(page=1)

    # TMDB API 응답에서 실제 영화 리스트는 "results"라는 키 안에 들어있다
    tmdb_movies = discover_resp["results"]

    # 2. 장르 목록 데이터 가져오기 (기존 코드)
    genre_resp = await fetch_genre_movies()
    genre_map = {genre["id"]: genre["name"] for genre in genre_resp["genres"]}

    # 3. (여기서) 준비된 'genre_map'을 인자로 툭툭 던져주기만 함
    movies = []

    for movie in tmdb_movies:

        converted_data = map_tmdb_movie(movie, genre_map)
        movies.append(converted_data)

    return movies
