## users.py
# 사용자 모델

from pydantic import EmailStr
from sqlmodel import SQLModel


class UserBase(SQLModel):
    email: EmailStr
    social : str
    name: str | None
    info: str | None
    photo_url: str | None
    # token : str | None = None
    # goals : str | None = None

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "email": "test@gmail.com",
                "social": "kakao",
                "name": "김영훈",
                "info": "반갑습니다",
                "photo_url": "https://www.google.com/",
            }
        }


class UserSign(SQLModel):
    email: EmailStr
    social: str

    class Config:
        schema_extra = {
            "example": {
                "email": "test@gmail.com",
                "social": "kakao"
            }
        }


class UserUpdate(SQLModel):
    name: str | None
    info: str | None
    photo_url: str | None

    class Config:
        schema_extra = {
            "example": {
                "name": "변경된 이름",
                "info": "변경된 소개",
                "photo_url": "변경된 사진 주소"
            }
        }