import logging
import httpx
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.config import settings
from app.rag.vectorstore import get_collection

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/health")
async def health_check():
    ollama_status = "ok"
    chroma_status = "ok"

    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            resp = await client.get(f"{settings.ollama_url}/api/tags")
            if resp.status_code != 200:
                ollama_status = "error"
    except Exception:
        ollama_status = "error"

    try:
        get_collection("san_xuat")
    except Exception:
        chroma_status = "error"

    overall = "ok" if ollama_status == "ok" and chroma_status == "ok" else "degraded"
    return {"status": overall, "ollama": ollama_status, "chroma": chroma_status}
