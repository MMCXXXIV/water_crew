from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from models import User
from security import hash_password
from sqlmodel import Session, SQLModel, select


class LoginRequest(SQLModel):
    full_name: str
    password: str


router = APIRouter(tags=["Auth"])


@router.post("/login")
def login(login: LoginRequest, session: Session = Depends(get_session)):
    statement = select(User).where(
        User.full_name == login.full_name,
        User.hashed_password == hash_password(login.password)
    )
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid name or password")

    return {
        "id": user.id,
        "full_name": user.full_name,
        "role": user.role
    }
