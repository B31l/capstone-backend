# StuDoIt Backend

노트·그룹 채팅·일정 관리 서비스 StuDoIt의 백엔드입니다.

2023년 캡스톤 팀 프로젝트로 개발했습니다.

- Python, FastAPI, SQLModel, MySQL
- [프론트엔드 저장소](https://github.com/B31l/capstone-frontend)

## 기능

- 사용자 등록·조회·수정
- 노트 작성·조회·수정·삭제
- 그룹 생성·참여자 관리
- 채팅 메시지 저장·조회
- WebSocket 메시지 전달

## 실행

MySQL 연결 정보를 프로젝트 루트의 `secrets.json`에 설정

```json
{
  "DB": {
    "user": "YOUR_DB_USER",
    "password": "YOUR_DB_PASSWORD",
    "host": "127.0.0.1",
    "port": 3306,
    "database": "YOUR_DB_NAME"
  }
}
```

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API 문서는 `http://127.0.0.1:8000/docs 참조

현재 환경에서 실행하려면 DB 초기화와 의존성 확인이 필요 (리포지토리에 인증정보 없음)
