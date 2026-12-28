
from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.routes.health import router as health_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.include_router(health_router)



@app.get("/")
def root():
    return {"message": "Your Company rag system"}

