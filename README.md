# College Management Backend (FastAPI)

This is the backend support system for the College Management System, designed to work with Kotlin-based Student and Admin mobile apps.

## Features (Version 1)

- **Database Support**: Async PostgreSQL (Production) and SQLite (Local Development) via SQLAlchemy.
- **Student App Endpoints**:
  - Mark attendance.
  - Submit leave requests.
  - Submit monthly feedback and surveys.
  - List courses and classes.
- **Admin App Endpoints**:
  - Manage students, teachers, and staff.
  - Generate leave reports (who is on leave, reason, duration).
  - Generate feedback summary reports (average ratings, categorized comments).
  - Manage finance data and teacher schedules.
- **AI Integration**: Placeholder for student risk prediction models.
- **Interactive Documentation**: Built-in Swagger UI and Redoc.

## Getting Started

### 1. Installation
Ensure you have Python 3.12+ installed.
```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration
The database connection is managed via `.env`. By default, it uses a local SQLite file (`test.db`).

### 3. Seed Sample Data
To quickly populate the database with test data:
```bash
python seed.py
```

### 4. Running the Server
```bash
python -m uvicorn main:app --reload --port 8001
```

### 5. Documentation
- Swagger UI: [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)
- Redoc: [http://127.0.0.1:8001/redoc](http://127.0.0.1:8001/redoc)

## Technology Stack
- **Framework**: FastAPI
- **Database**: PostgreSQL / SQLite
- **ORM**: SQLAlchemy (Async)
- **Validation**: Pydantic v2
- **Environment**: python-dotenv
