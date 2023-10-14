import os, json, ssl, smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import select

from database import get_session
from tables import Group, User
from models.groups import GroupCreate, GroupUpdate
from typing import List

group_router = APIRouter(
    tags=["Group"],
)


# 사용자 초대 -> 해당 사용자 이메일로 사용자 초대
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SECRET_FILE = os.path.join(BASE_DIR, '../secrets.json')
secrets = json.loads(open(SECRET_FILE).read())
KEY = secrets["KEY"]


@group_router.get("/invite")
async def invite(group_id: int, user_id: int, session=Depends(get_session)) -> dict:
    group = session.get(Group, group_id)
    if not Group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="그룹? 존재하지 않음"
        )

    user = session.get(User, user_id)
    if not User:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="유저? 존재하지 않음"
        )

    group.participants.append(user)
    session.add(group)
    session.commit()
    session.refresh(group)
    return group


@group_router.get("/participants")
async def show_participants(group_id: int, session=Depends(get_session)) -> List[User]:
    group = session.get(Group, group_id)
    if not Group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="그룹? 존재하지 않음"
        )

    return group.participants


# R
@group_router.get("/", response_model=List[Group])
async def show_groups(session=Depends(get_session)) -> List[Group]:
    groups = session.exec(
        select(Group)
    ).all()
    return groups


# R
@group_router.get("/{id}", response_model=Group)
async def show_group(id: int, session=Depends(get_session)) -> Group:
    group = session.get(Group, id)
    if group:
        return group
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# @group_router.get("/search/{keyword}")
# async def search_group(keyword: str, session=Depends(get_session)) -> List[Group]:
#     # groups = session.exec(
#     #     select(Group)
#     #     .where()
#     # ).all()
#     # return groups
#     ...


# C
@group_router.post("/new", response_model=Group)
async def creaet_group(input_data: GroupCreate, creator_id: int, session=Depends(get_session)) -> Group:
    creator = session.get(User, creator_id)
    if creator:
        group = Group()
        group_data = input_data.dict(exclude_unset=True)
        for key, value in group_data.items():
            setattr(group, key, value)
        group.creator_id = creator_id
        group.participants.append(creator)
        session.add(group)
        session.commit()
        session.refresh(group)
        return group

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음: 그룹 생성자"
    )


# U
# 그룹 수정 - title 및 body, 최근 업데이트 시간
@group_router.put("/edit/{id}")
async def edit_group(id: int, input_data: GroupUpdate, session=Depends(get_session)) -> Group:
    group = session.get(Group, id)
    if group:
        note_data = input_data.dict(exclude_unset=True)
        for key, value in note_data.items():
            setattr(group, key, value)

        session.add(group)
        session.commit()
        session.refresh(group)
        return group

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )


# D
# 그룹 삭제
@group_router.delete("/delete/{id}")
async def delete_group(id: int, session=Depends(get_session)) -> dict:
    group = session.get(Group, id)
    if group:
        session.delete(group)
        session.commit()
        return {
            "message": "그룹 삭제 성공"
        }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="존재하지 않음"
    )




# @group_router.get("/invite/{userID}/{groupID}")
# async def invite(user_id: int, group_id: int, session=Depends(get_session)) -> dict:
#     SMTP_SSL_PORT = 465
#     SMTP_SERVER = "smtp.gmail.com"
#     SENDER_EMAIL = KEY["mail"]["EMAIL"]
#     SENDER_PASSWORD = KEY["mail"]["PW"]
#
#     # RECEIVER_EMAIL = session.query(User).filter(User.id == user_id).first().email
#     RECEIVER_EMAIL = session.exec(
#         select(User)
#         .where(User.id == user_id)
#     ).first().email
#
#     context = ssl.create_default_context()
#     # group_name = session.query(Group).filter(Group.id == group_id).first().title
#     group_name = session.exec(
#         select(Group)
#         .where(Group.id == group_id)
#     ).first().title
#
#     link = f"http://localhost:8000/groups/join/{group_id}?user_id={user_id}"
#     html_content = f"""
#     <html>
#         <body>
#             <p>안녕하세요! StudyAPP에서 사용자에게 {group_name} 그룹 초대를 받았습니다.</p>
#             <p>다음 링크를 클릭하세요:</p>
#             <form action={link} method="post">
#             <button type="submit"><u>그룹초대수락</u></button>
#     </form>
#         </body>
#     </html>
#     """
#
#     msg = MIMEMultipart()
#     msg['From'] = SENDER_EMAIL
#     msg['To'] = RECEIVER_EMAIL
#     msg['Subject'] = "StudyApp 그룹 초대 안내"
#     msg.attach(MIMEText(html_content, 'html'))
#
#     with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_SSL_PORT, context=context) as server:
#         server.login(SENDER_EMAIL, SENDER_PASSWORD)
#         server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
#
#     return {
#         "INVITE": "SUCCESS"
#     }