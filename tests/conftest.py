"""Pytest configuration and fixtures."""

import asyncio
import pytest
from typing import AsyncGenerator
from httpx import AsyncClient
from fastapi.testclient import TestClient

from main import app


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def client():
    """Create a test client for FastAPI app."""
    return TestClient(app)


@pytest.fixture
async def async_client():
    """Create an async test client for FastAPI app."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def sample_health_response():
    """Sample health response data for testing."""
    return {
        "status": "healthy",
        "version": "0.1.0",
        "services": {
            "database": {
                "status": "healthy",
                "type": "PostgreSQL",
                "url": "postgresql://localhost:5432/testsolverdb"
            },
            "redis": {
                "status": "healthy", 
                "type": "Redis",
                "url": "redis://localhost:6379/0"
            }
        }
    }


# Configure pytest for async tests
def pytest_configure(config):
    """Configure pytest to handle async tests properly."""
    config.addinivalue_line("markers", "asyncio: mark test as asyncio")
