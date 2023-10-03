import os
import datetime

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile
from sqlmodel import select
from typing import List
from uuid import uuid4

from database import get_session
from tables import Note, User
from models.notes import NoteCreate, NoteUpdate

note_router = APIRouter(
    tags=["Note"],
)


# R
@note_router.get("/", response_model=List[Note])
async def show_notes(session=Depends(get_session)) -> List[Note]:
    notes = session.exec(
        select(Note)
    ).all()
    return notes


# R
@note_router.get("/{id}", response_model=Note)
async def show_note(id: int, session=Depends(get_session)) -> Note:
    note = session.get(Note, id)
    if note:
        return note
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# C
@note_router.post("/new", response_model=Note)
async def creaet_note(input_data: NoteCreate, writer_id: int, session=Depends(get_session)) -> Note:
    writer = session.get(User, writer_id)
    if writer:
        note = Note()
        note_data = input_data.dict(exclude_unset=True)
        for key, value in note_data.items():
            setattr(note, key, value)
        note.writer_id = writer_id
        note.created_date = datetime.datetime.now()
        note.last_updated_date = datetime.datetime.now()

        session.add(note)
        session.commit()
        session.refresh(note)
        return note

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음: 작성자"
    )


# U
# 노트 수정 - title 및 body, 최근 업데이트 시간
@note_router.put("/edit/{id}")
async def edit_note(id: int, input_data: NoteUpdate, session=Depends(get_session)):
    note = session.get(Note, id)
    if note:
        note_data = input_data.dict(exclude_unset=True)
        for key, value in note_data.items():
            setattr(note, key, value)
        note.last_updated_date = datetime.datetime.now()

        session.add(note)
        session.commit()
        session.refresh(note)
        return note

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# D
# 노트 삭제
@note_router.delete("/delete/{id}")
async def delete_note(id: int, session=Depends(get_session)):
    note = session.get(Note, id)
    if note:
        session.delete(note)
        session.commit()
        return {
            "message": "노트 삭제 성공"
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# 사진 업로드
@note_router.post("/photo/new")
async def upload_photo(file: UploadFile) -> dict:
    UPLOAD_DIR = "./photo"  # 이미지를 저장할 서버 경로

    content = await file.read()
    filename = f"{str(uuid4())}.jpg"
    with open(os.path.join(UPLOAD_DIR, filename), "wb") as fp:
        fp.write(content)   # 서버 로컬 스토리지에 이미지 쓰기 작업 수행

    return {
        "filename": filename
    }


# 사진 다운로드
# @note_router.get("/photo/download/{photo_id}")
# async def download_photo(photo_id: int, session=Depends(get_session)):
#     ...
