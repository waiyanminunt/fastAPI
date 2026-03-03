from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime

# Student Schemas
class StudentBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    enrollment_date: date

    class Config:
        from_attributes = True

# Teacher Schemas
class TeacherBase(BaseModel):
    full_name: str
    email: EmailStr
    department: str

class TeacherCreate(TeacherBase):
    pass

class Teacher(TeacherBase):
    id: int

    class Config:
        from_attributes = True

# Staff Schemas
class StaffBase(BaseModel):
    full_name: str
    email: EmailStr
    role: str
    department: str

class StaffCreate(StaffBase):
    pass

class Staff(StaffBase):
    id: int

    class Config:
        from_attributes = True

# Course Schemas
class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None
    credits: int

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int

    class Config:
        from_attributes = True

# Class Schemas
class ClassBase(BaseModel):
    course_id: int
    teacher_id: int
    schedule_time: str
    room: str

class ClassCreate(ClassBase):
    pass

class Class(ClassBase):
    id: int

    class Config:
        from_attributes = True

# Attendance Schemas
class AttendanceBase(BaseModel):
    student_id: Optional[int] = None
    teacher_id: Optional[int] = None
    staff_id: Optional[int] = None
    class_id: Optional[int] = None
    status: str = "Present"

class AttendanceCreate(AttendanceBase):
    pass

class Attendance(AttendanceBase):
    id: int
    date: date

    class Config:
        from_attributes = True

# Leave Request Schemas
class LeaveRequestBase(BaseModel):
    student_id: Optional[int] = None
    teacher_id: Optional[int] = None
    staff_id: Optional[int] = None
    start_date: date
    end_date: date
    reason: str
    status: str = "Pending"

class LeaveRequestCreate(LeaveRequestBase):
    pass

class LeaveRequest(LeaveRequestBase):
    id: int

    class Config:
        from_attributes = True

# Attendance Survey Schemas
class AttendanceSurveyBase(BaseModel):
    person_id: int
    person_type: str # "Student", "Teacher", "Staff"
    survey_response: str
    is_completed: bool = False

class AttendanceSurveyCreate(AttendanceSurveyBase):
    pass

class AttendanceSurvey(AttendanceSurveyBase):
    id: int
    date: date

    class Config:
        from_attributes = True

# Feedback Survey Schemas
class FeedbackSurveyBase(BaseModel):
    student_id: Optional[int] = None
    staff_id: Optional[int] = None
    teacher_id: Optional[int] = None
    title: str
    rating: int
    comments: str
    category: str

class FeedbackSurveyCreate(FeedbackSurveyBase):
    pass

class FeedbackSurvey(FeedbackSurveyBase):
    id: int
    date: date

    class Config:
        from_attributes = True

# Feedback Report Summarization Schemas
class FeedbackCategorySummary(BaseModel):
    category: str
    average_rating: float
    total_feedbacks: int
    latest_comments: List[str]

class AdminFeedbackSummaryReport(BaseModel):
    date_generated: datetime
    overall_average_rating: float
    total_feedbacks: int
    category_summaries: List[FeedbackCategorySummary]

# Monthly Feedback Schemas
class MonthlyFeedbackBase(BaseModel):
    student_id: int
    month: str
    feedback_text: str
    rating: int

class MonthlyFeedbackCreate(MonthlyFeedbackBase):
    pass

class MonthlyFeedback(MonthlyFeedbackBase):
    id: int

    class Config:
        from_attributes = True

# Finance Data Schemas
class FinanceDataBase(BaseModel):
    category: str
    amount: float
    description: Optional[str] = None

class FinanceDataCreate(FinanceDataBase):
    pass

class FinanceData(FinanceDataBase):
    id: int
    transaction_date: date

    class Config:
        from_attributes = True

# Admin Team Schemas
class AdminTeamBase(BaseModel):
    full_name: str
    role: str
    email: EmailStr

class AdminTeamCreate(AdminTeamBase):
    pass

class AdminTeam(AdminTeamBase):
    id: int

    class Config:
        from_attributes = True

# Reporting Schemas
class PersonSummary(BaseModel):
    id: int
    full_name: str
    email: str
    role_or_dept: str

class LeaveReportEntry(BaseModel):
    person: PersonSummary
    person_type: str
    leave_requests: List[LeaveRequest]
    total_leave_days: int

class AdminLeaveReport(BaseModel):
    date_generated: datetime
    student_leaves: List[LeaveReportEntry]
    teacher_leaves: List[LeaveReportEntry]
    staff_leaves: List[LeaveReportEntry]

# AI Model Prediction Schemas
class AIModelPredictionBase(BaseModel):
    student_id: int
    prediction_type: str
    prediction_score: float
    metadata_info: Optional[str] = None

class AIModelPredictionCreate(AIModelPredictionBase):
    pass

class AIModelPrediction(AIModelPredictionBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True
