
"""
Main FastAPI application entry point for the Research Agent system.
Receives instructions from Telegram bot → stores in SQLite → allows workers to poll & complete.
"""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.config import settings
from app.database import init_db
from app.routers import instructions, health

# Create FastAPI application
app = FastAPI(
    title="Cogito Proxy Queue API",
    description=(
        "Backend for receiving research instructions from Telegram bot, "
        "storing them in SQLite, and allowing worker agents to claim & complete tasks."
    ),
    version="0.1.0",
    docs_url="/docs" if settings.FASTAPI_ENV != "production" else None,
    redoc_url=None,
    openapi_url="/openapi.json" if settings.FASTAPI_ENV != "production" else None,
)

# Include routers (endpoints)
app.include_router(instructions.router)
app.include_router(health.router)


# Global exception handler (optional but very useful)
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "error": str(exc) if settings.FASTAPI_ENV != "production" else None,
        },
    )


# Startup event – initialize database tables
@app.on_event("startup")
async def startup_event():
    init_db()
    print(f"Database initialized at: {settings.DB_PATH}")
    print(f"Images directory:     {settings.IMAGES_DIR}")


# Basic root endpoint (optional)
@app.get("/", tags=["general"])
async def root():
    return {
        "message": "Research Agent Queue API",
        "status": "running",
        "environment": settings.FASTAPI_ENV,
        "docs": "/docs" if settings.FASTAPI_ENV != "production" else "disabled",
    }

# Only run with `python -m app.main` (for development)
# In production use: uvicorn app.main:app --host 0.0.0.0 --port 8000

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.FASTAPI_ENV == "development",
        log_level="info",
    )