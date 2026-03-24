from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from models import Base

DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost/adtech"


engine = create_async_engine(
    DATABASE_URL,
    echo=False,

    # 🔥 THIS is what matters
    pool_size=10,        # number of persistent connections
    max_overflow=20,     # extra temporary connections
    pool_timeout=30,     # wait time before failing
    pool_recycle=1800    # refresh connections every 30 min
)


# Async session factory
async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def init_db():
    """Create tables if they don't exist."""
    #engine.begin(): 1. Acquires / checks out a real database connection from the connection pool  2. Immediately starts a transaction on that connection (equivalent to sending "BEGIN" to the database)
    async with engine.begin() as conn:  #"with" means: Do something to set up a resource → let me use it inside a block → automatically clean it up afterward — no matter what happens (even if there's an error)."
        await conn.run_sync(Base.metadata.create_all)  #Base.metadata.create_all is a sync function so we use run_sync to safely run it in an async function


#above engine.begin() creates and returns an context manager object(
#when the async with block starts python calls the context manager's __aenter()__ method
#the method returns a database connection object(type AsyncConnection) and assign it to conn
#when the function is finished _aend__ is called