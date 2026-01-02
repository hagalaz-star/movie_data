from app.schemas.review import Reviews
from fastapi import APIRouter


router = APIRouter(prefix="/reviews")


@router.post("/", tags=["reviews"], response_model=Reviews)
async def userReviews():
    pass
