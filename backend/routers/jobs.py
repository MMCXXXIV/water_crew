from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from models import Job

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/", response_model=Job)
def create_job(job: Job, session: Session = Depends(get_session)):
    session.add(job)
    session.commit()
    session.refresh(job)
    return job

@router.get("/", response_model=List[Job])
def get_jobs(worker: Optional[str] = None, session: Session = Depends(get_session)):
    statement = select(Job)
    if worker:
        statement = statement.where(Job.assigned_worker == worker)
    return session.exec(statement).all()

@router.patch("/{job_id}/status", response_model=Job)
def update_job_status(job_id: int, new_status: str, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    job.status = new_status
    job.updated_at = datetime.utcnow()
    session.add(job)
    session.commit()
    session.refresh(job)
    return job

@router.delete("/{job_id}")
def delete_job(job_id: int, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    session.delete(job)
    session.commit()
    return {"ok": True}
