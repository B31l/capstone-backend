## main.py
# uvicorn main:app --reload

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from starlette.middleware.cors import CORSMiddleware
from connectionManager import ConnectionManager
from routes.chats import chat_router
from routes.groups import group_router
from routes.notes import note_router
from routes.plans import plan_router
from routes.todos import todo_router
from routes.users import user_router
import datetime
import json
import uvicorn

app = FastAPI()
app.include_router(chat_router, prefix="/chat")
app.include_router(group_router, prefix="/group")
app.include_router(note_router, prefix="/note")
app.include_router(plan_router, prefix="/plan")
app.include_router(todo_router, prefix="/todo")
app.include_router(user_router, prefix="/user")
manager = ConnectionManager()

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

# html = """
# <!DOCTYPE html>
# <html>
#     <head>
#         <title>Chat</title>
#     </head>
#     <body>
#         <h1>WebSocket Chat</h1>
#         <h2>Your ID: <span id="ws-id"></span></h2>
#         <form action="" onsubmit="sendMessage(event)">
#             <input type="text" id="messageText" autocomplete="off"/>
#             <button>Send</button>
#         </form>
#         <ul id='messages'>
#         </ul>
#         <script>
#             var client_id = Date.now()
#             document.querySelector("#ws-id").textContent = client_id;
#             var ws = new WebSocket(`ws://localhost:8000/ws/${client_id}`);
#             ws.onmessage = function(event) {
#                 var messages = document.getElementById('messages')
#                 var message = document.createElement('li')
#                 var content = document.createTextNode(event.data)
#                 message.appendChild(content)
#                 messages.appendChild(message)
#             };
#             function sendMessage(event) {
#                 var input = document.getElementById("messageText")
#                 ws.send(input.value)
#                 input.value = ''
#                 event.preventDefault()
#             }
#         </script>
#     </body>
# </html>
# """


@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    now = datetime.datetime.now()
    current_time = now.strftime("%H:%M")
    try:
        while True:
            data = await websocket.receive_text()
            # await manager.send_personal_message(f"You wrote: {data}", websocket)
            message = {"time": current_time, "clientId": client_id, "message": data}
            print(message)
            await manager.broadcast(data)

    except Exception as e:
        print(e)

    finally:
        await manager.disconnect(websocket)
        message = {"time": current_time, "clientId": client_id, "message": "Offline"}
        print(message)
        
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
