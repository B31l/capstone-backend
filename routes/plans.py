from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import select

from database import get_session
from tables import User
from models.users import UserSign, UserUpdate
from typing import List

plan_router = APIRouter(
    tags=["Plan"],
)