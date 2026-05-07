import ast
import logging
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

from app.rag.vectorstore import get_collection

logger = logging.getLogger(__name__)
router = APIRouter()

VALID_MODULES = {"san_xuat", "crm"}


@router.get("/questions")
async def get_questions(
    module: str,
    x_apex_user: str = Header(default=""),
):
    if module not in VALID_MODULES:
        return JSONResponse(
            status_code=400,
            content={"error": {"code": "INVALID_MODULE", "message": f"Module '{module}' không hợp lệ."}},
        )
    try:
        collection = get_collection(module)
        results = collection.get(include=["metadatas"])
        seen: set[str] = set()
        questions = []
        for meta in results.get("metadatas", []):
            raw = meta.get("questions", "[]")
            try:
                qs = ast.literal_eval(raw) if raw else []
            except Exception:
                qs = []
            file_stem = meta.get("file_name", "doc").replace(".md", "")
            for i, q in enumerate(qs):
                if isinstance(q, str) and q not in seen:
                    seen.add(q)
                    questions.append({"id": f"{module}_{file_stem}_{i:03d}", "text": q})
        return {"questions": questions}
    except Exception as e:
        logger.error(f"Error fetching questions for {module}: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": {"code": "INTERNAL_ERROR", "message": "Không thể tải danh sách câu hỏi."}},
        )
