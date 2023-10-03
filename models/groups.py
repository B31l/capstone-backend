## groups.py
# 그룹 모델

from sqlmodel import SQLModel


class GroupBase(SQLModel):
    title: str
    info: str

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "정보처리기사 준비",
                "info": "스터디 그룹입니다.",
            }
        }


class GroupCreate(SQLModel):
    title: str
    info: str | None

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "생성할 그룹 이름",
                "info": "생성할 그룹 설명",
            }
        }


class GroupUpdate(SQLModel):
    title: str | None
    info: str | None

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "변경할 그룹 이름",
                "info": "변경할 그룹 설명",
            }
        }