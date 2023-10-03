## tables.py
# alembic revision --autogenerate
# alembic upgrade head

from sqlmodel import Field, Relationship, SQLModel
from models.chats import ChatBase
from models.groups import GroupBase
from models.notes import NoteBase
from models.plans import PlanBase
from models.todos import TodoBase
from models.users import UserBase
from typing import List, Optional


class Chat(ChatBase, table=True):
    id: int = Field(default=None, primary_key=True)

    # 그룹
    group_id: Optional[int] = Field(default=None, foreign_key="group.id")
    group: Optional["Group"] = Relationship(back_populates="chats")

    # 채팅 작성자
    writer_id: Optional[int] = Field(default=None, foreign_key="user.id")
    writer: Optional["User"] = Relationship(back_populates="chats")


# Group 및 생성자의 링크 테이블(N:N)
class GroupUserLink(SQLModel, table=True):
    group_id: Optional[int] = Field(
        default=None, foreign_key="group.id", primary_key=True
    )
    user_id: Optional[int] = Field(
        default=None, foreign_key="user.id", primary_key=True
    )


class Group(GroupBase, table=True):
    id: int = Field(default=None, primary_key=True)
    chats: List[Chat] = Relationship(back_populates="group")

    # 그룹 생성자
    creator_id: Optional[int] = Field(default=None, foreign_key="user.id")
    creator: Optional["User"] = Relationship(back_populates="created_groups")

    # 그룹 참가자
    participants: List["User"] = Relationship(back_populates="participated_groups", link_model=GroupUserLink)


class Note(NoteBase, table=True):
    id: int = Field(default=None, primary_key=True)
    writer_id: Optional[int] = Field(default=None, foreign_key="user.id")
    writer: Optional["User"] = Relationship(back_populates="notes")


class Plan(PlanBase, table=True):
    id: int = Field(default=None, primary_key=True)
    writer_id: Optional[int] = Field(default=None, foreign_key="user.id")
    writer: Optional["User"] = Relationship(back_populates="plans")


class Todo(TodoBase, table=True):
    id: int = Field(default=None, primary_key=True)
    writer_id: Optional[int] = Field(default=None, foreign_key="user.id")
    writer: Optional["User"] = Relationship(back_populates="todos")


class User(UserBase, table=True):
    id: int = Field(default=None, primary_key=True)
    chats: List[Chat] = Relationship(back_populates="writer")
    notes: List[Note] = Relationship(back_populates="writer")
    plans: List[Plan] = Relationship(back_populates="writer")
    todos: List[Todo] = Relationship(back_populates="writer")

    # 생성한 그룹
    created_groups: List[Group] = Relationship(back_populates="creator")

    # 참여한 그룹
    participated_groups: List[Group] = Relationship(back_populates="participants", link_model=GroupUserLink)