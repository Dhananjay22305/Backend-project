from fastapi import FastAPI
from app.api.v1.api import api_router
from app.db.session import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Assignment", version="1.0.0")

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def health_check():
    return {"status": "online", "message": "Backend is running smoothly"}