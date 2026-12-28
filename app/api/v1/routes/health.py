import logging

from fastapi import APIRouter, HTTPException, status

from app.db.session import check_db_connection


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1",
    tags=["health"],
)


@router.get("/health")
async def health_check():
    return {"status": "healthy"}


@router.get("/health/db")
async def database_health_check():
    try:
        is_connected = await check_db_connection()

        if not is_connected:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Database connection failed",
            )

        return {"database": "connected"}

    except HTTPException:
        raise

    except Exception:
        logger.exception("Database health check failed")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        )