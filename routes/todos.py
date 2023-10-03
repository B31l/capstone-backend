from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from typing import List

from database import get_session
from tables import Todo, User
from models.todos import TodoCreate, TodoUpdate

todo_router = APIRouter(
    tags=["Todo"],
)

# R
@todo_router.get("/", response_model=List[Todo])
async def show_todos(session=Depends(get_session)) -> List[Todo]:
    todos = session.exec(
        select(Todo)
    ).all()
    return todos


# R
@todo_router.get("/{id}", response_model=Todo)
async def show_todo(id: int, session=Depends(get_session)) -> Todo:
    todo = session.get(Todo, id)
    if todo:
        return todo
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# C
@todo_router.post("/new", response_model=Todo)
async def creaet_todo(input_data: TodoCreate, writer_id: int, session=Depends(get_session)) -> Todo:
    writer = session.get(User, writer_id)
    if writer:
        todo = Todo()
        todo_data = input_data.dict(exclude_unset=True)
        for key, value in todo_data.items():
            setattr(todo, key, value)
        todo.writer_id = writer_id
        todo.isCompleted = False    # 기본값: False

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음: 작성자"
    )


# U
# 수정 - task 및 isCompleted
@todo_router.put("/edit/{id}")
async def edit_todo(id: int, input_data: TodoUpdate, session=Depends(get_session)):
    todo = session.get(Todo, id)
    if todo:
        todo_data = input_data.dict(exclude_unset=True)
        for key, value in todo_data.items():
            setattr(todo, key, value)

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# D
# 노트 삭제
@todo_router.delete("/delete/{id}")
async def delete_todo(id: int, session=Depends(get_session)):
    todo = session.get(Todo, id)
    if todo:
        session.delete(todo)
        session.commit()
        return {
            "message": "Todo 삭제 성공"
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )