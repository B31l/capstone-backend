## notes.py
# 노트 모델

import datetime
from sqlalchemy.dialects.mysql import TEXT
from sqlmodel import Column, Field, JSON, SQLModel
from typing import List


class NoteBase(SQLModel):
    title: str
    body: str = Field(sa_column=Column(TEXT))
    dir: str
    tags: List[str] | None = Field(sa_column=Column(JSON))
    created_date: datetime.datetime
    last_updated_date: datetime.datetime

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "노트 제목",
                "body": "노트 내용",
                "dir": "/home",
                "tags": ["python", "java"],
                "created_date": "2023-09-15 00:12:27.200961",
                "last_updated_date": "2023-09-15 00:12:27.200961"
            }
        }


class NoteCreate(SQLModel):
    title: str
    body: str
    dir: str
    tags: List[str] | None

    class Config:
        schema_extra = {
            "example": {
                "title": "노트 제목",
                "body": "노트 내용",
                "dir": "/home/",
                "tags": ["python", "java"],
            }
        }


class NoteUpdate(SQLModel):
    title: str | None
    body: str | None
    dir: str | None
    tags: List[str] | None

    class Config:
        schema_extra = {
            "example": {
                "title": "변경된 노트 제목",
                "body": "변경된 노트 내용",
                "dir": "/home/updated",
                "tags": ["python", "java", "C"],
            }
        }