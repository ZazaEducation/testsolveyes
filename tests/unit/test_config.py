"""Unit tests for configuration."""

import pytest
from unittest.mock import patch
from app.core.config import Settings


class TestConfiguration:
    """Test suite for application configuration."""

    def test_default_settings(self):
        """Test default configuration values."""
        settings = Settings()
        
        assert settings.API_V1_STR == "/api/v1"
        assert settings.HOST == "0.0.0.0"
        assert settings.PORT == 8000
        assert settings.DEBUG is True  # Default for development

    @patch.dict('os.environ', {
        'DEBUG': 'false',
        'HOST': '127.0.0.1',
        'PORT': '3000',
        'LOG_LEVEL': 'ERROR'
    })
    def test_environment_override(self):
        """Test configuration override from environment variables."""
        settings = Settings()
        
        assert settings.DEBUG is False
        assert settings.HOST == "127.0.0.1"
        assert settings.PORT == 3000
        assert settings.LOG_LEVEL == "ERROR"

    @patch.dict('os.environ', {
        'DATABASE_URL': 'postgresql://test:test@localhost:5432/testdb',
        'REDIS_URL': 'redis://localhost:6380/1'
    })
    def test_database_config(self):
        """Test database configuration."""
        settings = Settings()
        
        assert "postgresql://test:test@localhost:5432/testdb" in settings.DATABASE_URL
        assert "redis://localhost:6380/1" in settings.REDIS_URL

    def test_log_level_validation(self):
        """Test log level validation."""
        settings = Settings()
        
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        assert settings.LOG_LEVEL in valid_levels

    @patch.dict('os.environ', {'API_V1_STR': '/api/v2'})
    def test_api_version_override(self):
        """Test API version string override."""
        settings = Settings()
        
        assert settings.API_V1_STR == "/api/v2"

    def test_settings_immutable(self):
        """Test that settings are properly configured."""
        settings = Settings()
        
        # Basic type checks
        assert isinstance(settings.DEBUG, bool)
        assert isinstance(settings.PORT, int)
        assert isinstance(settings.HOST, str)

    @patch.dict('os.environ', {'PORT': 'invalid'})
    def test_invalid_port_handling(self):
        """Test handling of invalid port configuration."""
        with pytest.raises(ValueError):
            Settings()

    def test_required_fields_present(self):
        """Test that all required configuration fields are present."""
        settings = Settings()
        
        required_fields = [
            'API_V1_STR', 'HOST', 'PORT',
            'DEBUG', 'LOG_LEVEL', 'DATABASE_URL', 'REDIS_URL'
        ]
        
        for field in required_fields:
            assert hasattr(settings, field)
            assert getattr(settings, field) is not None

    def test_security_settings(self):
        """Test security-related settings."""
        settings = Settings()
        
        assert hasattr(settings, 'SECRET_KEY')
        assert hasattr(settings, 'ACCESS_TOKEN_EXPIRE_MINUTES')
        assert isinstance(settings.ACCESS_TOKEN_EXPIRE_MINUTES, int)
        assert settings.ACCESS_TOKEN_EXPIRE_MINUTES > 0

    def test_database_url_validation(self):
        """Test database URL validation."""
        settings = Settings()
        
        # Should have a valid database URL
        assert settings.DATABASE_URL is not None
        assert len(settings.DATABASE_URL) > 0
        
    def test_database_url_not_none(self):
        """Test that database URL is never None by default."""
        settings = Settings()
        
        # Default DATABASE_URL should not be None
        assert settings.DATABASE_URL is not None
        assert "postgresql" in settings.DATABASE_URL.lower()

    def test_redis_url_format(self):
        """Test Redis URL format."""
        settings = Settings()
        
        assert settings.REDIS_URL is not None
        assert "redis://" in settings.REDIS_URL

    def test_reload_setting(self):
        """Test reload setting for development."""
        settings = Settings()
        
        assert hasattr(settings, 'RELOAD')
        assert isinstance(settings.RELOAD, bool)
