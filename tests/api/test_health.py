"""Tests for health endpoints."""

import pytest
from fastapi.testclient import TestClient


class TestHealthEndpoints:
    """Test suite for health check endpoints."""

    def test_quick_health_check(self, client: TestClient):
        """Test quick health check endpoint."""
        response = client.get("/api/v1/health/quick")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["status"] == "healthy"
        assert data["message"] == "TestSolver AI is running"
        assert "timestamp" in data

    def test_full_health_check_endpoint_exists(self, client: TestClient):
        """Test that full health check endpoint exists and responds."""
        response = client.get("/api/v1/health/")
        
        # Should return either 200 (healthy) or 503 (unhealthy)
        assert response.status_code in [200, 503]
        
        data = response.json()
        if response.status_code == 503:
            # If unhealthy, response is in 'detail' field due to HTTPException
            assert "detail" in data
            data = data["detail"]
        
        # Check basic response structure
        assert "status" in data
        assert "timestamp" in data
        assert "version" in data
        assert "services" in data
        
        # Check that services are being tested
        services = data["services"]
        assert "database" in services
        assert "redis" in services
        
        # Each service should have status and type
        for service_name, service_info in services.items():
            assert "status" in service_info
            assert "type" in service_info

    def test_health_check_response_format(self, client: TestClient):
        """Test health check response format is consistent."""
        response = client.get("/api/v1/health/quick")
        
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        
        data = response.json()
        
        # Should have expected fields
        required_fields = ["status", "timestamp", "message"]
        for field in required_fields:
            assert field in data

    def test_health_check_timestamp_format(self, client: TestClient):
        """Test that health check timestamp is properly formatted."""
        response = client.get("/api/v1/health/quick")
        
        assert response.status_code == 200
        data = response.json()
        
        # Timestamp should be a string
        assert isinstance(data["timestamp"], str)
        
        # Should be in ISO format (basic validation)
        timestamp = data["timestamp"]
        assert "T" in timestamp  # ISO format contains 'T'

    def test_health_check_status_values(self, client: TestClient):
        """Test that health check status has valid values."""
        response = client.get("/api/v1/health/quick")
        
        assert response.status_code == 200
        data = response.json()
        
        # Status should be a valid value
        valid_statuses = ["healthy", "unhealthy"]
        assert data["status"] in valid_statuses

    def test_health_check_consistency(self, client: TestClient):
        """Test that health checks are consistent across multiple calls."""
        responses = []
        for _ in range(3):
            response = client.get("/api/v1/health/quick")
            assert response.status_code == 200
            responses.append(response.json())
        
        # All responses should have the same status and message
        base_response = responses[0]
        for response in responses[1:]:
            assert response["status"] == base_response["status"]
            assert response["message"] == base_response["message"]

    def test_health_check_performance(self, client: TestClient):
        """Test that health checks respond quickly."""
        import time
        
        start_time = time.time()
        response = client.get("/api/v1/health/quick")
        end_time = time.time()
        
        assert response.status_code == 200
        
        # Should respond very quickly (less than 0.5 seconds)
        elapsed = end_time - start_time
        assert elapsed < 0.5, f"Health check took too long: {elapsed:.2f} seconds"

    def test_full_health_check_service_details(self, client: TestClient):
        """Test that full health check provides service details."""
        response = client.get("/api/v1/health/")
        
        # Should return either 200 or 503
        assert response.status_code in [200, 503]
        
        data = response.json()
        if response.status_code == 503:
            data = data["detail"]
        
        # Check service details
        services = data["services"]
        
        # Database service details
        if "database" in services:
            db_service = services["database"]
            assert "status" in db_service
            assert "type" in db_service
            assert db_service["type"] == "PostgreSQL"
        
        # Redis service details
        if "redis" in services:
            redis_service = services["redis"]
            assert "status" in redis_service
            assert "type" in redis_service
            assert redis_service["type"] == "Redis"

    def test_health_check_version_info(self, client: TestClient):
        """Test that health check includes version information."""
        response = client.get("/api/v1/health/")
        
        assert response.status_code in [200, 503]
        
        data = response.json()
        if response.status_code == 503:
            data = data["detail"]
        
        assert "version" in data
        assert data["version"] == "0.1.0"

    def test_health_endpoint_error_handling(self, client: TestClient):
        """Test health endpoint error handling."""
        # Test invalid HTTP method
        response = client.post("/api/v1/health/quick")
        assert response.status_code == 405  # Method Not Allowed
        
        # Test invalid path
        response = client.get("/api/v1/health/invalid")
        assert response.status_code == 404  # Not Found
