from sqlalchemy import Column, Integer, String, ForeignKey, Float, Date, DateTime, Boolean, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    enrollment_date = Column(Date, default=func.now())
    
    attendances = relationship("Attendance", back_populates="student")
    feedbacks = relationship("MonthlyFeedback", back_populates="student")
    leave_requests = relationship("LeaveRequest", back_populates="student")

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    department = Column(String)
    
    classes = relationship("Class", back_populates="teacher")
    leave_requests = relationship("LeaveRequest", back_populates="teacher")
    attendances = relationship("Attendance", back_populates="teacher")

class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    role = Column(String) # e.g., "Janitor", "Security", "IT Support"
    department = Column(String)
    
    leave_requests = relationship("LeaveRequest", back_populates="staff")
    attendances = relationship("Attendance", back_populates="staff")

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    credits = Column(Integer)
    
    classes = relationship("Class", back_populates="course")

class Class(Base):
    __tablename__ = "classes"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    schedule_time = Column(String) # e.g., "Mon 10:00-12:00"
    room = Column(String)

    course = relationship("Course", back_populates="classes")
    teacher = relationship("Teacher", back_populates="classes")
    attendances = relationship("Attendance", back_populates="class_obj")

class Attendance(Base):
    __tablename__ = "attendances"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=True)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=True)
    date = Column(Date, default=func.now())
    status = Column(String, default="Present") # e.g., "Present", "Absent", "Leave"

    student = relationship("Student", back_populates="attendances")
    teacher = relationship("Teacher", back_populates="attendances")
    staff = relationship("Staff", back_populates="attendances")
    class_obj = relationship("Class", back_populates="attendances")

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=True)
    start_date = Column(Date)
    end_date = Column(Date)
    reason = Column(Text)
    status = Column(String, default="Pending") # e.g., "Pending", "Approved", "Rejected"
    
    student = relationship("Student", back_populates="leave_requests")
    teacher = relationship("Teacher", back_populates="leave_requests")
    staff = relationship("Staff", back_populates="leave_requests")

class AttendanceSurvey(Base):
    __tablename__ = "attendance_surveys"

    id = Column(Integer, primary_key=True, index=True)
    person_id = Column(Integer) # ID from Student, Teacher, or Staff
    person_type = Column(String) # "Student", "Teacher", "Staff"
    date = Column(Date, default=func.now())
    survey_response = Column(Text) # JSON-like string for survey answers
    is_completed = Column(Boolean, default=False)

class FeedbackSurvey(Base):
    __tablename__ = "feedback_surveys"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=True)
    staff_id = Column(Integer, ForeignKey("staff.id"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=True)
    title = Column(String)
    rating = Column(Integer) # 1-5 scale
    comments = Column(Text)
    date = Column(Date, default=func.now())
    category = Column(String) # e.g., "Facility", "Teaching", "Administration"

    student = relationship("Student")
    staff = relationship("Staff")
    teacher = relationship("Teacher")

class MonthlyFeedback(Base):
    __tablename__ = "monthly_feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    month = Column(String) # e.g., "2026-03"
    feedback_text = Column(Text)
    rating = Column(Integer) # 1-5 scale
    
    student = relationship("Student", back_populates="feedbacks")

class FinanceData(Base):
    __tablename__ = "finance_data"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String) # e.g., "Tuition", "Salary", "Infrastructure"
    amount = Column(Float)
    transaction_date = Column(Date, default=func.now())
    description = Column(Text)

class AdminTeam(Base):
    __tablename__ = "admin_team"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    role = Column(String)
    email = Column(String, unique=True, index=True)

# Placeholder for AI Model Predictions
class AIModelPrediction(Base):
    __tablename__ = "ai_predictions"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    prediction_type = Column(String) # e.g., "Dropout Risk", "Grade Prediction"
    prediction_score = Column(Float)
    timestamp = Column(DateTime, default=func.now())
    metadata_info = Column(Text) # JSON-like string for extra data
