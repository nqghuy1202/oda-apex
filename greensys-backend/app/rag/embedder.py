import logging
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)
_model: SentenceTransformer | None = None


def init_embedder():
    global _model
    logger.info("Loading embedding model paraphrase-multilingual-MiniLM-L12-v2...")
    _model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
    logger.info("Embedding model loaded.")


def embed(text: str) -> list[float]:
    if _model is None:
        raise RuntimeError("Embedder not initialized")
    return _model.encode(text).tolist()
