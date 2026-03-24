from fastapi import HTTPException
from redis_client import redis

async def check_rate_limit(user_id: int, limit: int = 10):
    key = f"rate:{user_id}:count"   # better prefix

    pipe = redis.pipeline()
    count = await redis.get(key)

    if count is None:
        # First request in this window → set expiration
        pipe.set(key, 1, ex=60)
    else:
        current = int(count)
        if current >= limit:
            raise HTTPException(429, "Rate limit exceeded")
        pipe.incr(key)
        # IMPORTANT: do NOT call expire() here again

    await pipe.execute()