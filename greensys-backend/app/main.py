import logging
import logging.handlers
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.rag.vectorstore import init_chroma
from app.rag.embedder import init_embedder
from app.db.connection import init_pool
from app.api.routes import query, ingest, questions, history, health


def _setup_logging():
    Path("logs").mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.handlers.RotatingFileHandler(
                "logs/greensys.log", maxBytes=10_000_000, backupCount=5
            ),
        ],
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    _setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting GreenSys backend...")
    init_embedder()
    init_chroma()
    try:
        init_pool()
    except Exception as e:
        logger.warning(f"Oracle DB init failed: {e}. History storage disabled.")
    logger.info("GreenSys backend ready.")
    yield
    logger.info("Shutting down.")


app = FastAPI(title="GreenSys API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.cors_origin],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(query.router, prefix="/api/v1")
app.include_router(ingest.router, prefix="/api/v1")
app.include_router(questions.router, prefix="/api/v1")
app.include_router(history.router, prefix="/api/v1")
