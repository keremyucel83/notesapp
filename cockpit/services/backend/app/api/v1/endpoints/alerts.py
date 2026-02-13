from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def list_alerts() -> dict[str, str]:
    """Return recent crisis alerts.

    TODO: Query alerts table, support pagination and filtering.
    """
    return {"status": "not_implemented"}
