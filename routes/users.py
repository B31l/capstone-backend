from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import select

from database import get_session
from tables import User, Group
from models.users import UserSign, UserUpdate
from typing import List

user_router = APIRouter(
    tags=["User"],
)


# 전체 User 조회
@user_router.get("/", response_model=List[User])
async def show_users(session=Depends(get_session)) -> List[User]:
    users = session.exec(
        select(User)
    ).all()
    return users


# id를 사용한 유저 조회
# 참고로 frontend에서 사용할 UID는 사용자의 id에, @100000000을 더한 값
@user_router.get("/{id}", response_model=User)
async def show_user(id: int, session=Depends(get_session)) -> User:
    user = session.get(User, id)
    if user:
        return user
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


@user_router.get("/participation/{id}", response_model=List[Group])
async def show_participation(id: int, session=Depends(get_session)) -> List[Group]:
    user = session.get(User, id)
    if user:
        return user.participated_groups
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )

# 로그인
@user_router.post('/signin', response_model=User)
async def sign_user_in(input_data: UserSign, session=Depends(get_session)) -> User:
    user = session.exec(
        select(User)
        .where(User.email == input_data.email, User.social == input_data.social)
    ).first()

    if user:
        return user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# 회원가입
@user_router.post('/signup', response_model=User)
async def sign_user_up(input_data: User, session=Depends(get_session)) -> User:
    user = session.exec(
        select(User)
        .where(User.email == input_data.email, User.social == input_data.social)
    ).first()

    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 가입되어 있음"
        )
    user = input_data
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


# 회원정보 수정
@user_router.put("/edit/{id}", response_model=User)
async def update_user(id: int, input_data: UserUpdate, session=Depends(get_session)) -> User:
    user = session.get(User, id)
    if user:
        user_data = input_data.dict(exclude_unset=True)   # 유저 정보 업데이트
        for key, value in user_data.items():
            setattr(user, key, value)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# 회원정보 삭제
@user_router.delete("/delete/{id}")
async def delete_user(id: int, session=Depends(get_session)) -> dict:
    user = session.get(User, id)
    if user:
        session.delete(user)
        session.commit()
        return {
            "message": "회원정보 삭제 성공"
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )