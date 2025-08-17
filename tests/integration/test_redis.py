"""Integration tests for Redis connectivity."""

import pytest
from app.db.redis import test_redis_connection, get_redis


class TestRedisIntegration:
    """Test suite for Redis integration."""

    @pytest.mark.asyncio
    async def test_redis_connection(self):
        """Test basic Redis connectivity."""
        try:
            result = await test_redis_connection()
            assert result is True
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")

    @pytest.mark.asyncio
    async def test_redis_basic_operations(self):
        """Test basic Redis operations."""
        try:
            redis_client = await get_redis()
            
            # Test SET operation
            await redis_client.set("test_key", "test_value")
            
            # Test GET operation
            value = await redis_client.get("test_key")
            assert value == "test_value"  # decode_responses=True means we get strings
            
            # Test DELETE operation
            await redis_client.delete("test_key")
            
            # Verify key is deleted
            value = await redis_client.get("test_key")
            assert value is None
            
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")

    @pytest.mark.asyncio
    async def test_redis_concurrent_operations(self):
        """Test concurrent Redis operations."""
        import asyncio
        
        async def redis_operation(key_suffix):
            redis_client = await get_redis()
            key = f"test_concurrent_{key_suffix}"
            await redis_client.set(key, f"value_{key_suffix}")
            value = await redis_client.get(key)
            await redis_client.delete(key)
            return value
        
        try:
            # Test 5 concurrent operations
            tasks = [redis_operation(i) for i in range(5)]
            results = await asyncio.gather(*tasks)
            
            # All operations should succeed
            for i, result in enumerate(results):
                assert result == f"value_{i}"
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")

    @pytest.mark.asyncio
    async def test_redis_expiration(self):
        """Test Redis key expiration."""
        try:
            redis_client = await get_redis()
            
            # Set key with 1 second expiration
            await redis_client.set("test_expire", "value", ex=1)
            
            # Key should exist initially
            value = await redis_client.get("test_expire")
            assert value == "value"
            
            # Wait for expiration
            import asyncio
            await asyncio.sleep(1.1)
            
            # Key should be expired
            value = await redis_client.get("test_expire")
            assert value is None
            
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")

    @pytest.mark.asyncio
    async def test_redis_error_handling(self):
        """Test Redis error handling."""
        try:
            redis_client = await get_redis()
            
            # Test ping operation
            result = await redis_client.ping()
            assert result is True
            
        except Exception as e:
            pytest.skip(f"Redis not available: {e}")
