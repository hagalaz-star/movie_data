from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    id: str
    password: int
    email: EmailStr


class UserLogin(BaseModel):
    id: str
    password: int
