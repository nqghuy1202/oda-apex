import re
import yaml
from pathlib import Path


def parse_frontmatter(content: str) -> tuple[dict, str]:
    if not content.startswith("---"):
        return {}, content
    end = content.find("\n---", 3)
    if end == -1:
        return {}, content
    raw_yaml = content[3:end].strip()
    body = content[end + 4:].strip()
    try:
        meta = yaml.safe_load(raw_yaml) or {}
    except yaml.YAMLError:
        meta = {}
    return meta, body


def chunk_markdown(text: str, chunk_size: int = 512, overlap: int = 50) -> list[str]:
    sections = re.split(r"\n(?=#{1,3} )", text)
    chunks = []
    for section in sections:
        words = section.split()
        if len(words) <= chunk_size:
            if section.strip():
                chunks.append(section.strip())
        else:
            for i in range(0, len(words), chunk_size - overlap):
                chunk = " ".join(words[i: i + chunk_size])
                if chunk.strip():
                    chunks.append(chunk.strip())
    return chunks


def process_document(file_name: str, content: str, module: str) -> list[dict]:
    from app.rag.embedder import embed

    meta, body = parse_frontmatter(content)
    chunks_text = chunk_markdown(body)
    chunks = []
    for i, text in enumerate(chunks_text):
        chunk_id = f"{module}_{Path(file_name).stem}_{i}"
        chunk_meta = {
            "file_name": file_name,
            "module": module,
            "chunk_index": i,
            "title": str(meta.get("title", "")),
            "action_buttons": str(meta.get("action_buttons", [])),
            "questions": str(meta.get("questions", [])),
        }
        chunks.append({
            "id": chunk_id,
            "text": text,
            "embedding": embed(text),
            "metadata": chunk_meta,
        })
    return chunks
