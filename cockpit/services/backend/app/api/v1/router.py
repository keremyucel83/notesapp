from fastapi import APIRouter

from app.api.v1.endpoints import health, alerts, sentiment

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(sentiment.router, prefix="/sentiment", tags=["sentiment"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
