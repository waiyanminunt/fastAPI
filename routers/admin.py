from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from datetime import datetime
try:
    from ..database import get_db
    from .. import models, schemas
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from database import get_db
    import models, schemas

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/teachers", response_model=schemas.Teacher)
async def create_teacher(teacher: schemas.TeacherCreate, db: AsyncSession = Depends(get_db)):
    db_teacher = models.Teacher(**teacher.dict())
    db.add(db_teacher)
    await db.commit()
    await db.refresh(db_teacher)
    return db_teacher

@router.post("/staff", response_model=schemas.Staff)
async def create_staff(staff: schemas.StaffCreate, db: AsyncSession = Depends(get_db)):
    db_staff = models.Staff(**staff.dict())
    db.add(db_staff)
    await db.commit()
    await db.refresh(db_staff)
    return db_staff

@router.post("/courses", response_model=schemas.Course)
async def create_course(course: schemas.CourseCreate, db: AsyncSession = Depends(get_db)):
    db_course = models.Course(**course.dict())
    db.add(db_course)
    await db.commit()
    await db.refresh(db_course)
    return db_course

@router.post("/finance", response_model=schemas.FinanceData)
async def create_finance_entry(finance: schemas.FinanceDataCreate, db: AsyncSession = Depends(get_db)):
    db_finance = models.FinanceData(**finance.dict())
    db.add(db_finance)
    await db.commit()
    await db.refresh(db_finance)
    return db_finance

@router.get("/reports/leave", response_model=schemas.AdminLeaveReport)
async def get_leave_report(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    from datetime import datetime
    
    # This logic would normally be more complex, but here's a basic DB-backed version
    student_result = await db.execute(select(models.Student))
    students = student_result.scalars().all()
    
    student_leaves = []
    for s in students:
        leave_result = await db.execute(select(models.LeaveRequest).where(models.LeaveRequest.student_id == s.id))
        leaves = leave_result.scalars().all()
        if leaves:
            student_leaves.append(schemas.LeaveReportEntry(
                person=schemas.PersonSummary(id=s.id, full_name=s.full_name, email=s.email, role_or_dept="Student"),
                person_type="Student",
                leave_requests=[schemas.LeaveRequest.from_orm(l) for l in leaves],
                total_leave_days=len(leaves) # Simplified
            ))
            
    return schemas.AdminLeaveReport(
        date_generated=datetime.now(),
        student_leaves=student_leaves,
        teacher_leaves=[], # Similar logic for teachers/staff
        staff_leaves=[]
    )

@router.get("/reports/feedback-summary", response_model=schemas.AdminFeedbackSummaryReport)
async def get_feedback_summary_report(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select, func
    from datetime import datetime
    
    # 1. Overall stats
    overall_result = await db.execute(select(func.avg(models.FeedbackSurvey.rating), func.count(models.FeedbackSurvey.id)))
    avg_rating, total_count = overall_result.one()
    
    # 2. Category-wise stats
    categories_result = await db.execute(select(models.FeedbackSurvey.category).distinct())
    categories = categories_result.scalars().all()
    
    category_summaries = []
    for cat in categories:
        cat_stats_result = await db.execute(select(func.avg(models.FeedbackSurvey.rating), func.count(models.FeedbackSurvey.id)).where(models.FeedbackSurvey.category == cat))
        cat_avg, cat_count = cat_stats_result.one()
        
        comments_result = await db.execute(select(models.FeedbackSurvey.comments).where(models.FeedbackSurvey.category == cat).limit(3))
        cat_comments = comments_result.scalars().all()
        
        category_summaries.append(schemas.FeedbackCategorySummary(
            category=cat,
            average_rating=float(cat_avg or 0),
            total_feedbacks=cat_count,
            latest_comments=cat_comments
        ))
        
    return schemas.AdminFeedbackSummaryReport(
        date_generated=datetime.now(),
        overall_average_rating=float(avg_rating or 0),
        total_feedbacks=total_count,
        category_summaries=category_summaries
    )

@router.get("/finance", response_model=List[schemas.FinanceData])
async def list_finance_data(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    result = await db.execute(select(models.FinanceData))
    return result.scalars().all()

@router.get("/teachers", response_model=List[schemas.Teacher])
async def list_teachers(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    result = await db.execute(select(models.Teacher))
    return result.scalars().all()
