
import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.db.session import engine


@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


@pytest.mark.asyncio
async def test_database_health_check():
    try:
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as client:
            response = await client.get("/api/v1/health/db")

        assert response.status_code == 200
        assert response.json() == {"database": "connected"}

    finally:
        await engine.dispose()
