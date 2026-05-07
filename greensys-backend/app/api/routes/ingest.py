import logging
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

from app.config import settings
from app.rag.chunker import process_document
from app.rag.vectorstore import upsert_chunks
from app.schemas import IngestRequest

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/documents/ingest")
async def ingest_document(
    request: IngestRequest,
    x_admin_key: str = Header(default=""),
):
    if x_admin_key != settings.admin_key:
        return JSONResponse(
            status_code=401,
            content={"error": {"code": "UNAUTHORIZED", "message": "Invalid admin key."}},
        )
    try:
        chunks = process_document(request.file_name, request.content, request.module)
        upsert_chunks(request.module, chunks)
        logger.info(f"Ingested {len(chunks)} chunks from {request.file_name} (module: {request.module})")
        return {"chunks_indexed": len(chunks), "document_id": f"{request.module}_{request.file_name}"}
    except Exception as e:
        logger.error(f"Ingest error for {request.file_name}: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": {"code": "INGEST_FAILED", "message": str(e)}},
        )
