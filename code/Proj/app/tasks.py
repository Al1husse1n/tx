from celery_worker import celery
from sqlalchemy.orm import Session
from database import async_session
from models import Impression
import asyncio

@celery.task
def log_impression_task(user_id: int, ad_id: int):
    """
    This runs in a separate worker process.
    Safe, retryable, scalable.
    """
    async def db_task():
        async with async_session() as session:
            impression = Impression(user_id=user_id, ad_id=ad_id)
            session.add(impression)
            await session.commit()

    asyncio.run(db_task())