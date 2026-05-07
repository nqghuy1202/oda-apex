import asyncio
import logging
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

from app.rag.pipeline import run_rag_pipeline
from app.llm.ollama import OllamaTimeoutError, OllamaUnavailableError
from app.db import history as history_db
from app.schemas import QueryRequest

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/query")
async def query_endpoint(
    request: QueryRequest,
    x_apex_user: str = Header(default=""),
):
    apex_user = x_apex_user or request.apex_user
    try:
        result = await run_rag_pipeline(request.question_text, request.module)
        asyncio.create_task(
            asyncio.to_thread(
                history_db.save_history,
                apex_user,
                request.question_text,
                result.answer_html,
            )
        )
        return result
    except OllamaTimeoutError:
        return JSONResponse(
            status_code=503,
            content={"error": {"code": "LLM_TIMEOUT", "message": "Không thể xử lý lúc này. Vui lòng tạo ticket Support."}},
        )
    except OllamaUnavailableError:
        return JSONResponse(
            status_code=503,
            content={"error": {"code": "LLM_UNAVAILABLE", "message": "AI assistant tạm thời không khả dụng. Vui lòng thử lại sau."}},
        )
    except Exception as e:
        logger.error(f"Unexpected error in /query: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": {"code": "INTERNAL_ERROR", "message": "Đã xảy ra lỗi. Vui lòng tạo ticket Support."}},
        )
