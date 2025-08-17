"""Redis connection and utilities."""

import redis.asyncio as redis
from app.core.config import settings

# Create Redis connection pool
redis_pool = redis.ConnectionPool.from_url(
    settings.REDIS_URL,
    encoding="utf-8",
    decode_responses=True
)

# Create Redis client
redis_client = redis.Redis(connection_pool=redis_pool)


async def get_redis():
    """Get Redis client."""
    return redis_client


async def test_redis_connection():
    """Test Redis connectivity."""
    try:
        await redis_client.ping()
        return True
    except Exception as e:
        print(f"Redis connection failed: {e}")
        return False