import logging
import chromadb
from chromadb import Collection

from app.config import settings

logger = logging.getLogger(__name__)
_client: chromadb.PersistentClient | None = None


def init_chroma():
    global _client
    logger.info(f"Initializing ChromaDB at {settings.chroma_path}")
    _client = chromadb.PersistentClient(path=settings.chroma_path)
    logger.info("ChromaDB initialized.")


def get_collection(module: str) -> Collection:
    if _client is None:
        raise RuntimeError("ChromaDB not initialized")
    return _client.get_or_create_collection(
        name=f"greensys_{module}",
        metadata={"hnsw:space": "cosine"},
    )


def search(module: str, embedding: list[float], top_k: int = 3) -> dict:
    collection = get_collection(module)
    count = collection.count()
    if count == 0:
        return {"documents": [[]], "metadatas": [[]], "distances": [[1.0]]}
    results = collection.query(
        query_embeddings=[embedding],
        n_results=min(top_k, count),
        include=["documents", "metadatas", "distances"],
    )
    return results


def upsert_chunks(module: str, chunks: list[dict]):
    collection = get_collection(module)
    collection.upsert(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        embeddings=[c["embedding"] for c in chunks],
        metadatas=[c["metadata"] for c in chunks],
    )
    logger.info(f"Upserted {len(chunks)} chunks into greensys_{module}")
