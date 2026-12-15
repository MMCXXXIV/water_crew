from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import datetime, timezone


# --- JOB ---
class Job(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    work_type: str = "Pipe Repair"  # e.g., Pipe Repair, Road Digging
    location: str  # e.g., "Brivibas iela 45"
    description: Optional[str] = None  # Extra instructions for the crew
    urgency: str = "Normal"  # "Normal" or "Urgent"
    status: str = "To Do"  # "To Do", "In Progress", "Done"
    assigned_worker: str  # Worker's name
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = None


class Comment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    job_id: int = Field(foreign_key="job.id")
    author_name: str
    text: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# --- ROLES ---
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str
    full_name: str = Field(unique=True, index=True) # Prevents duplicate usernames
    role: str = "WORKER"  # "ADMIN" or "WORKER"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
