"""TestSolver AI - Main application entry point."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.exceptions import RequestValidationError
import logging

from app.core.config import settings
from app.core.logging import setup_logging
from app.core.exceptions import TestSolverException
from app.core.error_handlers import (
    validation_exception_handler,
    testsolver_exception_handler, 
    http_exception_handler,
    general_exception_handler
)
from app.api.api_v1.api import api_router

# Setup structured logging
setup_logging()

logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="TestSolver AI",
    description="A simple API that processes test documents (PDF/images) and returns questions with AI-generated answers using RAG multi-agent processing.",
    version="0.1.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else [],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware for security
if not settings.DEBUG:
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["localhost", "127.0.0.1"]
    )

# Add error handlers
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(TestSolverException, testsolver_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# Add API router
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.on_event("startup")
async def startup_event():
    """Application startup event."""
    logger.info("🚀 TestSolver AI starting up...")
    logger.info(f"Debug mode: {settings.DEBUG}")
    logger.info(f"API docs available at: http://{settings.HOST}:{settings.PORT}/docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event."""
    logger.info("👋 TestSolver AI shutting down...")


@app.get("/")
async def root():
    """Root endpoint with basic API information."""
    return {
        "message": "Welcome to TestSolver AI",
        "description": "Upload test documents and get questions with AI-generated answers",
        "docs": "/docs",
        "version": "0.1.0",
        "status": "Phase 0 - Development Environment Ready"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level=settings.LOG_LEVEL.lower()
    )