from datetime import datetime
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session, select
from database import get_session
from models import Job, Comment

router = APIRouter(prefix="/jobs", tags=["Comment"])

@router.post("/{job_id}/comments", response_model=Comment)
def create_comment(job_id: int, comment: Comment, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    comment.job_id = job_id

    session.add(comment)
    session.commit()
    session.refresh(comment)
    return comment


@router.get("/{job_id}/comments", response_model=List[Comment])
def get_comments(job_id: int, session: Session = Depends(get_session)):
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    comments = select(Comment)
    if job:
        comments = comments.where(Comment.job_id == job_id)
    results = session.exec(comments).all()
    return results
