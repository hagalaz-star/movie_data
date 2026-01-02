from app.schemas.user import UserCreate, UserLogin
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/user")


@router.post("/", tags=["user"], response_model=UserCreate)
async def userCreate():
    pass


@router.post("/login", tags=["login"], response_model=UserLogin)
async def userLogin():
    pass
