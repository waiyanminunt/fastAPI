import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from database import get_db
import models, schemas

router = APIRouter(prefix="/student", tags=["Student"])

@router.post("/", response_model=schemas.Student)
async def create_student(student: schemas.StudentCreate, db: AsyncSession = Depends(get_db)):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    await db.commit()
    await db.refresh(db_student)
    return db_student

@router.get("/{student_id}", response_model=schemas.Student)
async def get_student_details(student_id: int, db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    result = await db.execute(select(models.Student).where(models.Student.id == student_id))
    db_student = result.scalar_one_or_none()
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@router.post("/attendance", response_model=schemas.Attendance)
async def mark_attendance(attendance: schemas.AttendanceCreate, db: AsyncSession = Depends(get_db)):
    db_attendance = models.Attendance(**attendance.dict())
    db.add(db_attendance)
    await db.commit()
    await db.refresh(db_attendance)
    return db_attendance

@router.post("/leave", response_model=schemas.LeaveRequest)
async def request_leave(leave: schemas.LeaveRequestCreate, db: AsyncSession = Depends(get_db)):
    db_leave = models.LeaveRequest(**leave.dict())
    db.add(db_leave)
    await db.commit()
    await db.refresh(db_leave)
    return db_leave

@router.get("/courses", response_model=List[schemas.Course])
async def list_courses(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    result = await db.execute(select(models.Course))
    return result.scalars().all()

@router.post("/feedback", response_model=schemas.MonthlyFeedback)
async def submit_feedback(feedback: schemas.MonthlyFeedbackCreate, db: AsyncSession = Depends(get_db)):
    db_feedback = models.MonthlyFeedback(**feedback.dict())
    db.add(db_feedback)
    await db.commit()
    await db.refresh(db_feedback)
    return db_feedback

@router.post("/survey", response_model=schemas.FeedbackSurvey)
async def submit_feedback_survey(survey: schemas.FeedbackSurveyCreate, db: AsyncSession = Depends(get_db)):
    db_survey = models.FeedbackSurvey(**survey.dict())
    db.add(db_survey)
    await db.commit()
    await db.refresh(db_survey)
    return db_survey
