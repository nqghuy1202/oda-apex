"""Re-index all documents in documents/ directory.

Usage:
    python scripts/reindex_all.py
    python scripts/reindex_all.py --module san_xuat
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

from app.rag.embedder import init_embedder
from app.rag.vectorstore import init_chroma, upsert_chunks
from app.rag.chunker import process_document


def reindex(module_filter: str | None = None):
    init_embedder()
    init_chroma()

    docs_dir = Path("documents")
    total_chunks = 0

    for md_file in sorted(docs_dir.rglob("*.md")):
        module = md_file.parent.name
        if module_filter and module != module_filter:
            continue
        content = md_file.read_text(encoding="utf-8")
        chunks = process_document(md_file.name, content, module)
        upsert_chunks(module, chunks)
        logger.info(f"  {md_file.relative_to(docs_dir)}: {len(chunks)} chunks")
        total_chunks += len(chunks)

    logger.info(f"Reindex complete. Total chunks indexed: {total_chunks}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", help="Reindex only this module (e.g. san_xuat)")
    args = parser.parse_args()
    reindex(args.module)
