import asyncio
import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from database import Base
import models
from datetime import date

# Use SQLite for seeding locally
DATABASE_URL = "sqlite+aiosqlite:///./test.db"

async def seed_data():
    engine = create_async_engine(DATABASE_URL, echo=True)
    AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        # Add Students
        s1 = models.Student(full_name="John Doe", email="john@example.com", phone="123456789")
        s2 = models.Student(full_name="Jane Smith", email="jane@example.com", phone="987654321")
        session.add_all([s1, s2])

        # Add Teachers
        t1 = models.Teacher(full_name="Dr. Alan Turing", email="turing@college.edu", department="Computer Science")
        session.add(t1)

        # Add Staff
        st1 = models.Staff(full_name="Alice Staff", email="alice@staff.com", role="IT Admin", department="IT")
        session.add(st1)

        # Add Courses
        c1 = models.Course(title="Introduction to AI", description="Basics of Artificial Intelligence", credits=4)
        session.add(c1)

        # Add Feedback Surveys
        f1 = models.FeedbackSurvey(student_id=1, title="Great course", rating=5, comments="I loved the AI course!", category="Teaching")
        f2 = models.FeedbackSurvey(student_id=2, title="Facility issue", rating=2, comments="The AC in room 101 is not working.", category="Facility")
        f3 = models.FeedbackSurvey(staff_id=1, title="Admin process", rating=4, comments="The new registration process is efficient.", category="Administration")
        session.add_all([f1, f2, f3])

        await session.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    asyncio.run(seed_data())
