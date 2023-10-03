## chats.py
# 그룹 채팅 모델

import datetime
from sqlmodel import SQLModel


class ChatBase(SQLModel):
    body: str
    time: datetime.datetime

    class Config:
        arbitrary_types_allowed = True
