# FinanceIQ Backend

Production-ready backend for FinanceIQ built with FastAPI, MySQL, and SQLAlchemy.

## Prerequisites

- Python 3.9+
- MySQL Server

## Setup Instructions

1. **Create and activate a virtual environment:**
```bash
cd backend
python -m venv venv
# On Windows
venv\Scripts\activate
# On Unix or MacOS
source venv/bin/activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Database Configuration:**
- Ensure MySQL is running.
- Create a database named `financeiq` in MySQL.
- Update the `.env` file in the `backend` directory with your MySQL credentials.

4. **Run Migrations:**
Initialize the database tables using Alembic:
```bash
alembic upgrade head
```
*(To create new migrations later when models change: `alembic revision --autogenerate -m "description"`)*

5. **Run the Application:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

6. **Access API Documentation:**
Open your browser and navigate to:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Architecture

This project follows Clean Architecture principles:
- **`app/models`**: SQLAlchemy database models.
- **`app/schemas`**: Pydantic models for data validation.
- **`app/repositories`**: Data access layer for database operations.
- **`app/services`**: Business logic layer.
- **`app/api`** & **`app/modules`**: API routes and endpoints.
- **`app/core`**: Configuration, security, and dependencies.
