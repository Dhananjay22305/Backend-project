# Backend Project Assignment

## Setup Instructions
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `.\venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the server: `uvicorn app.main:app --reload`

## Project Architecture
- **FastAPI**: High-performance web framework.
- **SQLAlchemy**: ORM for SQLite persistence.
- **Pydantic**: Strict data validation and settings management.
- **Modular Structure**: Separation of concerns using the Service-Repository pattern.

## Features Implemented
- Input Validation (Pydantic schemas)
- Persistent Storage (SQLite)
- Soft Delete logic (Database models)
- Standardized Error Responses (HTTPException)