import os
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlmodel import Session, select

from database import engine, create_db_and_tables
from models import User
from security import hash_password
from routers import auth, jobs, comments

load_dotenv()

app = FastAPI(title="Water Crew API")

app.include_router(auth.router)
app.include_router(jobs.router)
app.include_router(comments.router)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    with Session(engine) as session:
        existing_admin = session.exec(select(User).where(User.role == "ADMIN")).first()
        if not existing_admin:
            admin_name = os.getenv("ADMIN_NAME", "Admin")
            admin_password = os.getenv("ADMIN_PASSWORD")

            if not admin_password:
                raise RuntimeError("ADMIN_PASSWORD is missing in .env")

            admin = User(
                full_name=admin_name,
                hashed_password=hash_password(admin_password),
                role="ADMIN"
            )
            session.add(admin)
            session.commit()
