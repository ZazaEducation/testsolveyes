"""Custom exceptions for TestSolver AI."""

from typing import Any, Dict, Optional


class TestSolverException(Exception):
    """Base exception for TestSolver AI."""
    
    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class ValidationError(TestSolverException):
    """Validation error exception."""
    
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message, 422, details)


class NotFoundError(TestSolverException):
    """Resource not found exception."""
    
    def __init__(self, message: str = "Resource not found", details: Optional[Dict[str, Any]] = None):
        super().__init__(message, 404, details)


class DatabaseError(TestSolverException):
    """Database operation error exception."""
    
    def __init__(self, message: str = "Database operation failed", details: Optional[Dict[str, Any]] = None):
        super().__init__(message, 500, details)


class RedisError(TestSolverException):
    """Redis operation error exception."""
    
    def __init__(self, message: str = "Redis operation failed", details: Optional[Dict[str, Any]] = None):
        super().__init__(message, 500, details)


class ProcessingError(TestSolverException):
    """Document processing error exception."""
    
    def __init__(self, message: str = "Document processing failed", details: Optional[Dict[str, Any]] = None):
        super().__init__(message, 422, details)