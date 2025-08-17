"""Test database and Redis connectivity."""

import asyncio
import sys
import os

# Add the project root to the path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.db.session import engine
from app.db.redis import test_redis_connection
from sqlalchemy import text


async def test_database_connection():
    """Test PostgreSQL database connectivity."""
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT version()"))
            version = result.fetchone()[0]
            print(f"✅ Database connection successful")
            print(f"   PostgreSQL version: {version}")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False


async def test_redis():
    """Test Redis connectivity."""
    try:
        result = await test_redis_connection()
        if result:
            print("✅ Redis connection successful")
            return True
        else:
            print("❌ Redis connection failed")
            return False
    except Exception as e:
        print(f"❌ Redis connection failed: {e}")
        return False


async def main():
    """Run all connection tests."""
    print("Testing infrastructure connections...\n")
    
    db_ok = await test_database_connection()
    redis_ok = await test_redis()
    
    print(f"\nResults:")
    print(f"Database: {'✅ OK' if db_ok else '❌ FAILED'}")
    print(f"Redis:    {'✅ OK' if redis_ok else '❌ FAILED'}")
    
    if db_ok and redis_ok:
        print("\n🎉 All connections successful!")
        return 0
    else:
        print("\n⚠️  Some connections failed!")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)