"""Health check endpoints."""

from datetime import datetime
from typing import Dict, Any
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from app.db.session import engine
from app.db.redis import test_redis_connection
from sqlalchemy import text

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    timestamp: datetime
    version: str
    services: Dict[str, Any]


@router.get("/", response_model=HealthResponse, status_code=status.HTTP_200_OK)
async def health_check():
    """
    Health check endpoint that verifies all system dependencies.
    
    Returns:
        HealthResponse: System health status with service details
        
    Raises:
        HTTPException: 503 if any critical service is unavailable
    """
    timestamp = datetime.utcnow()
    services = {}
    overall_status = "healthy"
    
    # Test database connectivity
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT 1"))
            result.fetchone()
        services["database"] = {
            "status": "healthy",
            "type": "PostgreSQL",
            "url": "postgresql://localhost:5432/testsolverdb"
        }
    except Exception as e:
        services["database"] = {
            "status": "unhealthy",
            "error": str(e),
            "type": "PostgreSQL"
        }
        overall_status = "unhealthy"
    
    # Test Redis connectivity
    try:
        redis_ok = await test_redis_connection()
        if redis_ok:
            services["redis"] = {
                "status": "healthy",
                "type": "Redis",
                "url": "redis://localhost:6379/0"
            }
        else:
            services["redis"] = {
                "status": "unhealthy",
                "error": "Connection failed",
                "type": "Redis"
            }
            overall_status = "unhealthy"
    except Exception as e:
        services["redis"] = {
            "status": "unhealthy",
            "error": str(e),
            "type": "Redis"
        }
        overall_status = "unhealthy"
    
    # Determine HTTP status code
    status_code = status.HTTP_200_OK if overall_status == "healthy" else status.HTTP_503_SERVICE_UNAVAILABLE
    
    response = HealthResponse(
        status=overall_status,
        timestamp=timestamp,
        version="0.1.0",
        services=services
    )
    
    if overall_status == "unhealthy":
        raise HTTPException(
            status_code=status_code,
            detail=response.model_dump(mode="json")
        )
    
    return response


@router.get("/quick", status_code=status.HTTP_200_OK)
async def quick_health_check():
    """
    Quick health check endpoint without service testing.
    
    Returns:
        dict: Basic health status
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "message": "TestSolver AI is running"
    }