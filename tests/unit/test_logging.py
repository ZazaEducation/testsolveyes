"""Unit tests for logging configuration."""

import pytest
import logging
from unittest.mock import patch
from app.core.logging import setup_logging


class TestLogging:
    """Test suite for logging configuration."""

    def test_setup_logging_default(self):
        """Test default logging setup."""
        setup_logging()
        
        # Get root logger
        logger = logging.getLogger()
        
        # Should have handlers configured
        assert len(logger.handlers) > 0
        
        # Should have appropriate level
        assert logger.level <= logging.INFO

    def test_setup_logging_debug_level(self):
        """Test logging setup with debug level."""
        with patch('app.core.config.settings.LOG_LEVEL', 'DEBUG'):
            setup_logging()
            
            logger = logging.getLogger()
            assert logger.level <= logging.DEBUG

    def test_setup_logging_error_level(self):
        """Test logging setup with error level."""
        with patch('app.core.config.settings.LOG_LEVEL', 'ERROR'):
            setup_logging()
            
            logger = logging.getLogger()
            assert logger.level >= logging.ERROR

    def test_logger_creation(self):
        """Test creating loggers for different modules."""
        setup_logging()
        
        # Test creating loggers
        api_logger = logging.getLogger("app.api")
        db_logger = logging.getLogger("app.db")
        core_logger = logging.getLogger("app.core")
        
        # All should be logger instances
        assert isinstance(api_logger, logging.Logger)
        assert isinstance(db_logger, logging.Logger)
        assert isinstance(core_logger, logging.Logger)

    def test_log_message_formatting(self):
        """Test log message formatting."""
        setup_logging()
        
        logger = logging.getLogger("test_logger")
        
        # Test that we can log without errors
        try:
            logger.info("Test info message")
            logger.warning("Test warning message")
            logger.error("Test error message")
        except Exception as e:
            pytest.fail(f"Logging should not raise exceptions: {e}")

    def test_structured_logging_format(self):
        """Test structured logging format."""
        setup_logging()
        
        logger = logging.getLogger("test_structured")
        
        # Test logging with extra fields (structured logging)
        try:
            logger.info(
                "Test message",
                extra={
                    "user_id": "123",
                    "endpoint": "/api/v1/health",
                    "status_code": 200
                }
            )
        except Exception as e:
            pytest.fail(f"Structured logging should not raise exceptions: {e}")

    def test_logging_performance(self):
        """Test logging performance doesn't degrade significantly."""
        setup_logging()
        
        logger = logging.getLogger("performance_test")
        
        import time
        start_time = time.time()
        
        # Log 1000 messages
        for i in range(1000):
            logger.info(f"Performance test message {i}")
        
        end_time = time.time()
        elapsed = end_time - start_time
        
        # Should complete in reasonable time (less than 1 second)
        assert elapsed < 1.0, f"Logging took too long: {elapsed:.2f} seconds"
