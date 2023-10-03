from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import select

from database import get_session
from tables import Chat, Group, User
from typing import List

chat_router = APIRouter(
    tags=["Chat"],
)


# R (all)
@chat_router.get("/", response_model=List[Chat])
async def show_chats(session=Depends(get_session)) -> List[Chat]:
    chats = session.exec(
        select(Chat)
    ).all()
    return chats


# R
@chat_router.get("/{id}", response_model=Chat)
async def show_chat(id: int, session=Depends(get_session)) -> Chat:
    chat = session.get(Chat, id)
    if chat:
        return chat
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# C
@chat_router.post("/new", response_model=Chat)
async def creaet_chat(input_data: Chat, group_id: int, creator_id: int, session=Depends(get_session)) -> Group:
    group = session.get(Group, group_id)
    creator = session.get(User, creator_id)
    if creator and group:
        chat = Chat()
        chat_data = input_data.dict(exclude_unset=True)
        for key, value in chat_data.items():
            setattr(chat, key, value)
        chat.creator_id = creator_id
        chat.group_id = group_id

        session.add(chat)
        session.commit()
        session.refresh(chat)
        return chat

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음: 그룹 또는 사용자"
    )


# D
@chat_router.delete("/delete/{id}")
async def delete_chat(id: int, session=Depends(get_session)):
    chat = session.get(Chat, id)
    if chat:
        session.delete(chat)
        session.commit()
        return {
            "message": "메시지 삭제 성공"
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )