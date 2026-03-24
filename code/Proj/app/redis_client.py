import aioredis

# Create an async Redis client
# decode_responses=True converts bytes to str automatically
redis = aioredis.from_url("redis://localhost", decode_responses=True)

async def get_redis():
    """Return the Redis client instance (useful for dependency injection)."""
    return redis