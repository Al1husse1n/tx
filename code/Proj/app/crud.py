from sqlalchemy.future import select
from sqlalchemy import desc
from models import Ad
from database import async_session
from typing import List

async def get_top_ads(category: str, limit: int = 5) -> List[dict]:
    async with async_session() as session:
        stmt = select(Ad).where(Ad.category == category, Ad.active == True).order_by(desc(Ad.score)).limit(limit)
        result = await session.execute(stmt)
        ads_list = result.scalars().all()       
        return [{"id": ad.id, "name": ad.name, "category": ad.category, "score": ad.score} for ad in ads_list]