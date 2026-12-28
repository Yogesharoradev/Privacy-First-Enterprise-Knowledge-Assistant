import asyncio

from app.db.session import check_db_connection


async def main():
    result =  await check_db_connection()
    print(f"Database connection check: {result}")


asyncio.run(main())
