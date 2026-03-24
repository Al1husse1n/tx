from fastapi import FastAPI
import asyncio
from database import init_db
from crud import get_top_ads
from rate_limiter import check_rate_limit
from app.tasks import log_impression_task
from redis_client import redis
from schema import Ad
import json

app = FastAPI(title="AdTech ORM Backend")

# Startup event: initialize database
@app.on_event("startup")
async def startup():
    await init_db()

# Redis caching helper functions
async def get_cached_ads(category: str):
    cached = await redis.get(f"top_ads:{category}")
    if cached:
        return json.loads(cached)
    return None

async def cache_ads(category: str, ads):
    await redis.set(f"top_ads:{category}", str(ads), ex=60)

# Endpoint to serve ads
@app.get("/ads/{user_id}/{category}", response_model=Ad)
async def serve_ad(user_id: int, category: str):
    # Step 1: Rate limit
    await check_rate_limit(user_id)

    # Step 2: Cache check
    ads_list = await get_cached_ads(category)
    if not ads_list:
        # Step 3: Fetch from ORM DB
        ads_list = await get_top_ads(category)
        await cache_ads(category, ads_list)

    if not ads_list:
        return {"id": 0, "name": "No ads available", "category": category, "score": 0}

    # Step 4: Top ad
    top_ad = ads_list[0]

    log_impression_task.delay(user_id, top_ad['id'])
    #to use the above, you must run the following in different servers:
    #start redis: redis-server
    #start celery worker:  celery -A app.celery_worker.celery worker --loglevel=info
    #run fastapi: uvicorn app.main:app --reload

    return top_ad