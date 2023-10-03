## todos.py
# 사용자의 할 일 목록 모델

import datetime
from sqlmodel import SQLModel


class TodoBase(SQLModel):
    task: str
    isCompleted: bool
    date: datetime.date

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "task": "기말 과제",
                "isCompleted": False,
                "date": "2023-09-15"
            }
        }


class TodoCreate(SQLModel):
    task: str
    date: datetime.date

    class Config:
        schema_extra = {
            "example": {
                "task": "새로운 Todo",
                "date": "2023-09-16"
            }
        }


class TodoUpdate(SQLModel):
    task: str | None
    isCompleted: bool | None

    class Config:
        schema_extra = {
            "example": {
                "task": "변경된 Todo",
                "isCompleted": True,
            }
        }