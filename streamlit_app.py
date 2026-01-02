import os
from typing import Any

import requests
import streamlit as st


DEFAULT_API_BASE = os.getenv("MOVIE_API_URL", "http://localhost:8000")


def fetch_movies(api_base: str, keyword: str | None = None) -> list[dict[str, Any]]:
    params: dict[str, Any] = {}
    if keyword:
        params["keyword"] = keyword

    resp = requests.get(f"{api_base}/search/list", params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


def create_movie(api_base: str, payload: dict[str, Any]) -> list[dict[str, Any]]:
    resp = requests.post(f"{api_base}/search/", json=[payload], timeout=10)
    resp.raise_for_status()
    return resp.json()


def render_movie_card(movie: dict[str, Any]):
    title = movie.get("title", "Untitled")
    year = movie.get("year", 0)
    genre = movie.get("genre") or []
    story = movie.get("story") or "No overview yet."

    with st.expander(f"{title} ({year})", expanded=False):
        st.write(story)
        if genre:
            chips = ", ".join(genre)
        else:
            chips = "Unknown"
        st.caption(f"Genres: {chips}")


def main():
    st.set_page_config(page_title="Movie Dashboard", layout="wide")
    st.title("🎬 Movie Dashboard")
    st.caption(
        "FastAPI + SQLAlchemy 백엔드에 저장된 영화 데이터를 탐색하고 관리합니다."
    )

    if "api_base" not in st.session_state:
        st.session_state["api_base"] = DEFAULT_API_BASE

    with st.sidebar:
        st.header("API 설정")
        api_base = st.text_input(
            "FastAPI Base URL",
            value=st.session_state["api_base"],
            help="로컬에서 FastAPI를 실행 중이면 기본값을 그대로 사용하세요.",
        )
        sanitized = (api_base or "").rstrip("/")
        st.session_state["api_base"] = sanitized or DEFAULT_API_BASE
        st.divider()
        st.write(
            "📝 TIP: TMDB 데이터를 채우려면 CLI에서 `python scripts/load_tmdb.py`를 실행하세요."
        )

    browse_tab, create_tab = st.tabs(["🔎 Browse & Recommend", "➕ Add Movie"])

    with browse_tab:
        col_search, col_refresh = st.columns([4, 1])
        with col_search:
            keyword = st.text_input(
                "검색어 (제목)", placeholder="키워드를 입력하거나 비워두세요."
            )
        with col_refresh:
            refresh = st.button("Search / Refresh", use_container_width=True)

        movies: list[dict[str, Any]] = st.session_state.get("cached_movies", [])
        if refresh or not movies:
            try:
                movies = fetch_movies(st.session_state["api_base"], keyword or None)
                st.session_state["cached_movies"] = movies
                st.success(f"{len(movies)}개의 영화를 불러왔습니다.")
            except requests.RequestException as exc:
                st.error(f"목록을 불러오는 중 오류가 발생했습니다: {exc}")
                movies = []

        if movies:
            st.subheader("추천 / 최신 목록")
            highlight_count = min(3, len(movies))
            if highlight_count:
                cols = st.columns(highlight_count)
                for idx in range(highlight_count):
                    with cols[idx]:
                        movie = movies[idx]
                        st.metric(
                            label=movie.get("title", "제목 없음"),
                            value=movie.get("year", "연도 미상"),
                            delta=f"{', '.join(movie.get('genre', []))}" or "장르 미상",
                        )
            st.divider()
            st.subheader("전체 리스트")
            for movie in movies:
                render_movie_card(movie)
        else:
            st.info(
                "표시할 영화가 없습니다. TMDB 적재 스크립트를 실행하거나 직접 영화를 추가해보세요."
            )

    with create_tab:
        st.subheader("새 영화 추가")
        with st.form("movie_form", clear_on_submit=True):
            title = st.text_input("제목 *")
            story = st.text_area("줄거리", height=150)
            year = st.number_input(
                "개봉 연도", min_value=1800, max_value=2100, value=2024
            )
            genres_raw = st.text_input(
                "장르 (콤마로 구분)", placeholder="Drama, Thriller"
            )
            submitted = st.form_submit_button("저장")

            if submitted:
                if not title.strip():
                    st.warning("제목은 필수입니다.")
                else:
                    payload = {
                        "title": title.strip(),
                        "story": story.strip(),
                        "year": int(year),
                        "genre": [
                            g.strip() for g in genres_raw.split(",") if g.strip()
                        ],
                    }
                    try:
                        created = create_movie(st.session_state["api_base"], payload)
                        st.success(f"총 {len(created)}개의 레코드를 저장했습니다.")
                        st.session_state["cached_movies"] = []
                    except requests.RequestException as exc:
                        st.error(f"저장 중 오류가 발생했습니다: {exc}")


if __name__ == "__main__":
    main()
