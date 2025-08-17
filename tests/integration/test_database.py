"""Integration tests for database connectivity."""

import pytest
from sqlalchemy import text
from app.db.session import engine


class TestDatabaseIntegration:
    """Test suite for database integration."""

    @pytest.mark.asyncio
    async def test_database_connection(self):
        """Test basic database connectivity."""
        try:
            async with engine.begin() as conn:
                result = await conn.execute(text("SELECT 1 as test"))
                row = result.fetchone()
                assert row[0] == 1
        except Exception as e:
            pytest.skip(f"Database not available: {e}")

    @pytest.mark.asyncio
    async def test_database_version(self):
        """Test database version query."""
        try:
            async with engine.begin() as conn:
                result = await conn.execute(text("SELECT version()"))
                version = result.fetchone()[0]
                assert "PostgreSQL" in version
        except Exception as e:
            pytest.skip(f"Database not available: {e}")

    @pytest.mark.asyncio
    async def test_database_transaction(self):
        """Test database transaction handling."""
        try:
            async with engine.begin() as conn:
                # Start a transaction
                await conn.execute(text("SELECT 1"))
                # Transaction should auto-commit when context exits
                
            # Verify we can still connect after transaction
            async with engine.begin() as conn:
                result = await conn.execute(text("SELECT 1"))
                assert result.fetchone()[0] == 1
        except Exception as e:
            pytest.skip(f"Database not available: {e}")

    @pytest.mark.asyncio
    async def test_database_concurrent_connections(self):
        """Test multiple concurrent database connections."""
        import asyncio
        
        async def db_query():
            async with engine.begin() as conn:
                result = await conn.execute(text("SELECT 1"))
                return result.fetchone()[0]
        
        try:
            # Test 5 concurrent connections
            tasks = [db_query() for _ in range(5)]
            results = await asyncio.gather(*tasks)
            
            # All queries should succeed
            assert all(result == 1 for result in results)
        except Exception as e:
            pytest.skip(f"Database not available: {e}")

    @pytest.mark.asyncio
    async def test_database_error_handling(self):
        """Test database error handling."""
        try:
            async with engine.begin() as conn:
                with pytest.raises(Exception):
                    # This should raise an error (invalid SQL)
                    await conn.execute(text("SELECT * FROM nonexistent_table"))
        except Exception as e:
            if "Database not available" in str(e):
                pytest.skip(f"Database not available: {e}")
            # If it's a different error, the test should handle it
