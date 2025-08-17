"""Tests for main application endpoints."""

import pytest
from fastapi.testclient import TestClient


class TestMainEndpoints:
    """Test suite for main application endpoints."""

    def test_root_endpoint(self, client: TestClient):
        """Test root endpoint returns correct information."""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        
        expected_fields = [
            "message", "description", "docs", "version", "status"
        ]
        
        for field in expected_fields:
            assert field in data
        
        assert data["message"] == "Welcome to TestSolver AI"
        assert data["version"] == "0.1.0"
        assert data["docs"] == "/docs"
        assert data["status"] == "Phase 0 - Development Environment Ready"
        assert "test documents" in data["description"].lower()

    def test_docs_endpoint_accessible(self, client: TestClient):
        """Test that OpenAPI docs endpoint is accessible."""
        response = client.get("/docs")
        
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]

    def test_redoc_endpoint_accessible(self, client: TestClient):
        """Test that ReDoc endpoint is accessible."""
        response = client.get("/redoc")
        
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]

    def test_openapi_json_accessible(self, client: TestClient):
        """Test that OpenAPI JSON is accessible."""
        response = client.get("/api/v1/openapi.json")
        
        assert response.status_code == 200
        assert response.headers["content-type"] == "application/json"
        
        data = response.json()
        assert "openapi" in data
        assert "info" in data
        assert data["info"]["title"] == "TestSolver AI"
        assert data["info"]["version"] == "0.1.0"

    def test_nonexistent_endpoint_404(self, client: TestClient):
        """Test that nonexistent endpoints return 404."""
        response = client.get("/nonexistent")
        
        assert response.status_code == 404

    def test_api_cors_headers(self, client: TestClient):
        """Test that CORS headers are properly set for API endpoints."""
        # Test preflight request
        response = client.options("/api/v1/health/quick", headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Content-Type"
        })
        
        # Should allow CORS (since DEBUG=True allows all origins)
        assert response.status_code in [200, 204]
        
        # Test actual request with CORS headers
        response = client.get("/api/v1/health/quick", headers={
            "Origin": "http://localhost:3000"
        })
        
        assert response.status_code == 200
        # In debug mode, CORS should be enabled
        assert "access-control-allow-origin" in response.headers

    def test_application_startup_info(self, client: TestClient):
        """Test that application provides startup information."""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        
        # Should indicate this is Phase 0
        assert "Phase 0" in data["status"]
        
        # Should provide helpful information
        assert data["docs"] == "/docs"
        assert "TestSolver AI" in data["message"]

    def test_error_handling(self, client: TestClient):
        """Test basic error handling."""
        # Test invalid HTTP method on root
        response = client.post("/")
        
        assert response.status_code == 405  # Method Not Allowed

    def test_content_type_headers(self, client: TestClient):
        """Test that proper content-type headers are returned."""
        response = client.get("/")
        
        assert response.status_code == 200
        assert "application/json" in response.headers["content-type"]

    def test_multiple_requests_stability(self, client: TestClient):
        """Test handling multiple sequential requests."""
        # Make 5 sequential requests to verify stability
        for i in range(5):
            response = client.get("/")
            assert response.status_code == 200
            data = response.json()
            assert data["message"] == "Welcome to TestSolver AI"

    def test_api_response_consistency(self, client: TestClient):
        """Test that API responses are consistent."""
        # Make multiple requests and verify consistency
        responses = []
        for _ in range(3):
            response = client.get("/")
            responses.append(response.json())
        
        # All responses should have the same structure
        base_response = responses[0]
        for response in responses[1:]:
            assert response["message"] == base_response["message"]
            assert response["version"] == base_response["version"]
            assert response["status"] == base_response["status"]

    def test_endpoint_performance(self, client: TestClient):
        """Test that endpoints respond in reasonable time."""
        import time
        
        start_time = time.time()
        response = client.get("/api/v1/health/quick")
        end_time = time.time()
        
        assert response.status_code == 200
        
        # Should respond within reasonable time (less than 1 second)
        elapsed = end_time - start_time
        assert elapsed < 1.0, f"Request took too long: {elapsed:.2f} seconds"

    def test_health_endpoints_accessible(self, client: TestClient):
        """Test that health endpoints are accessible."""
        # Quick health check
        response = client.get("/api/v1/health/quick")
        assert response.status_code == 200
        
        # Full health check (may return 200 or 503)
        response = client.get("/api/v1/health/")
        assert response.status_code in [200, 503]
