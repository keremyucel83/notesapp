from fastapi import APIRouter

router = APIRouter()


@router.get("/trends")
async def get_sentiment_trends() -> dict[str, str]:
    """Return aggregated sentiment trends over time.

    TODO: Query TimescaleDB for time-bucketed sentiment scores.
    """
    return {"status": "not_implemented"}
