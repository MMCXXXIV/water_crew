import hashlib
from fastapi import Depends, Header, HTTPException
from sqlmodel import Session

from database import get_session
from models import User


def hash_password(plain_password: str) -> str:
    return hashlib.sha256(plain_password.encode()).hexdigest()


def get_current_user(
        x_user_id: int = Header(...),
        session: Session = Depends(get_session)
) -> User:
    user = session.get(User, x_user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated: invalid user ID")
    return user


def require_admin(
        current_user: User = Depends(get_current_user)
) -> User:
    if current_user.role != "ADMIN":
        raise HTTPException(status_code=403, detail="Forbidden: Admin privileges required")
    return current_user
