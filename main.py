## main.py
# uvicorn main:app --reload

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from routes.chats import chat_router
from routes.groups import group_router
from routes.notes import note_router
from routes.plans import plan_router
from routes.todos import todo_router
from routes.users import user_router
import uvicorn

app = FastAPI()
app.include_router(chat_router, prefix="/chat")
app.include_router(group_router, prefix="/group")
app.include_router(note_router, prefix="/note")
app.include_router(plan_router, prefix="/plan")
app.include_router(todo_router, prefix="/todo")
app.include_router(user_router, prefix="/user")

# CORS 예외 URL 설정
# React 기본 포트인 3000 등록
origins = [
    "*",
    # "http://localhost:3000",
]

# 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True, # request에서 cookie 허용
    allow_methods=["*"],    # 전체 method 허용
    allow_headers=["*"],    # 전체 header 허용
)


@app.get("/")
async def welcome() -> dict:
    return {
        "message": "Hello World"
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
