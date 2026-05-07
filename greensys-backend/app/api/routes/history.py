import logging
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

from app.db import history as history_db

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/history")
async def get_history(
    limit: int = 20,
    x_apex_user: str = Header(default=""),
):
    if not x_apex_user:
        return JSONResponse(
            status_code=400,
            content={"error": {"code": "UNAUTHORIZED", "message": "X-Apex-User header required."}},
        )
    try:
        records = history_db.get_history(x_apex_user, limit=min(limit, 100))
        return {"history": records}
    except Exception as e:
        logger.error(f"Error fetching history for {x_apex_user}: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": {"code": "INTERNAL_ERROR", "message": "Không thể tải lịch sử hội thoại."}},
        )
