"""Global error handlers for TestSolver AI."""

import logging
import traceback
import uuid
from typing import Dict, Any

from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exceptions import TestSolverException

logger = logging.getLogger(__name__)


class ErrorResponse:
    """Standardized error response format."""
    
    def __init__(
        self,
        error_type: str,
        message: str,
        details: Dict[str, Any] = None,
        request_id: str = None
    ):
        self.error_type = error_type
        self.message = message
        self.details = details or {}
        self.request_id = request_id or str(uuid.uuid4())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary format."""
        response = {
            "error": self.error_type,
            "message": self.message,
            "request_id": self.request_id
        }
        
        if self.details:
            response["details"] = self.details
            
        return response


async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle Pydantic validation errors."""
    request_id = str(uuid.uuid4())
    
    logger.warning(
        f"Validation error - Request ID: {request_id} - Path: {request.url.path} - Error: {str(exc)}"
    )
    
    error_response = ErrorResponse(
        error_type="validation_error",
        message="Request validation failed",
        details={"validation_errors": str(exc)},
        request_id=request_id
    )
    
    return JSONResponse(
        status_code=422,
        content=error_response.to_dict()
    )


async def testsolver_exception_handler(request: Request, exc: TestSolverException) -> JSONResponse:
    """Handle custom TestSolver exceptions."""
    request_id = str(uuid.uuid4())
    
    logger.error(
        f"TestSolver error - Request ID: {request_id} - Path: {request.url.path} - "
        f"Error: {exc.message} - Details: {exc.details}"
    )
    
    error_response = ErrorResponse(
        error_type=exc.__class__.__name__.lower(),
        message=exc.message,
        details=exc.details,
        request_id=request_id
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response.to_dict()
    )


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """Handle FastAPI HTTP exceptions."""
    request_id = str(uuid.uuid4())
    
    logger.warning(
        f"HTTP error - Request ID: {request_id} - Path: {request.url.path} - "
        f"Status: {exc.status_code} - Detail: {exc.detail}"
    )
    
    error_response = ErrorResponse(
        error_type="http_error",
        message=exc.detail if isinstance(exc.detail, str) else "HTTP error occurred",
        details=exc.detail if isinstance(exc.detail, dict) else {},
        request_id=request_id
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response.to_dict()
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle unexpected exceptions."""
    request_id = str(uuid.uuid4())
    
    logger.error(
        f"Unexpected error - Request ID: {request_id} - Path: {request.url.path} - "
        f"Error: {str(exc)} - Traceback: {traceback.format_exc()}"
    )
    
    error_response = ErrorResponse(
        error_type="internal_error",
        message="An unexpected error occurred",
        details={"error_id": request_id},
        request_id=request_id
    )
    
    return JSONResponse(
        status_code=500,
        content=error_response.to_dict()
    )