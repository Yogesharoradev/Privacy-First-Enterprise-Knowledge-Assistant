
import os

from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.pool import NullPool

from app.core.config import settings


engine_options = {
    "echo": settings.ENVIRONMENT == "development",
    "pool_pre_ping": True,
}

# Disable connection pooling only during tests.
if os.getenv("TESTING") == "1":
    engine_options["poolclass"] = NullPool
else:
    engine_options["pool_size"] = 5
    engine_options["max_overflow"] = 10


engine = create_async_engine(
    settings.DATABASE_URL,
    **engine_options,
)


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def check_db_connection() -> bool:
    from sqlalchemy import text

    async with engine.connect() as connection:
        result = await connection.execute(text("SELECT 1"))
        return result.scalar_one() == 1
