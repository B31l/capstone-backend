## plans.py
# 일정 모델

import datetime
from sqlmodel import SQLModel


class PlanBase(SQLModel):
    title: str
    location: str
    notes: str
    start_date: datetime.datetime
    end_date: datetime.datetime

    class Config:
        arbitrary_types_allowed = True
        schema_extra = {
            "example": {
                "title": "기말 과제",
                "location": "이건 뭐더라",
                "notes": "이거는 수정이 필요해보임",
                "start_date": "2023-09-15 00:12:27.200961",
                "end_date": "2023-09-16 00:12:27.200961"

            }
        }


class PlanCreate(SQLModel):
    ...


class PlanUpdate(SQLModel):
    ...
