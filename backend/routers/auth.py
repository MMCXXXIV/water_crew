from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from models import User
from security import hash_password, require_admin
from sqlmodel import Session, SQLModel, select


class LoginRequest(SQLModel):
    full_name: str
    password: str


class RegisterUser(SQLModel):
    full_name: str
    password: str
    role: str = "WORKER"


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


@router.post("/users", dependencies=[Depends(require_admin)])
def create_user(register: RegisterUser, session: Session = Depends(get_session)):
    statement = select(User).where(
        User.full_name == register.full_name,
    )
    user = session.exec(statement).first()

    if user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(
        full_name=register.full_name,
        hashed_password=hash_password(register.password),
        role=register.role
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return {
        "id": new_user.id,
        "full_name": new_user.full_name,
        "role": new_user.role
    }


@router.get("/users", dependencies=[Depends(require_admin)])
def get_users(session: Session = Depends(get_session)):
    statement = select(User)

    users = session.exec(statement).all()
    return [{"id": u.id, "full_name": u.full_name, "role": u.role} for u in users]

