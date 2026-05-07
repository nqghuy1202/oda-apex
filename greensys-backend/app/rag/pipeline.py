import ast
import logging
from pathlib import Path

from app.config import settings
from app.rag.embedder import embed
from app.rag.vectorstore import search
from app.llm.ollama import generate
from app.schemas import ActionButton, SuggestedQuestion, QueryResponse

logger = logging.getLogger(__name__)

_rag_prompt: str | None = None
_no_context_message: str | None = None


def _load_prompts():
    global _rag_prompt, _no_context_message
    prompts_dir = Path(__file__).parent.parent / "prompts"
    _rag_prompt = (prompts_dir / "rag_system.txt").read_text(encoding="utf-8")
    _no_context_message = (prompts_dir / "no_context.txt").read_text(encoding="utf-8").strip()


async def run_rag_pipeline(question_text: str, module: str) -> QueryResponse:
    if _rag_prompt is None:
        _load_prompts()

    embedding = embed(question_text)
    results = search(module, embedding, top_k=settings.top_k_chunks)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    best_distance = distances[0] if distances else 1.0
    fallback = best_distance > (1.0 - settings.similarity_threshold) or not documents

    if fallback:
        return QueryResponse(
            answer_html=_no_context_message,
            action_buttons=[],
            suggested_questions=[],
            fallback_to_ticket=True,
            source_docs=[],
        )

    context = "\n\n---\n\n".join(documents)
    prompt = _rag_prompt.format(context=context, question=question_text)
    answer_html = await generate(prompt)

    action_buttons: list[ActionButton] = []
    suggested_questions: list[SuggestedQuestion] = []
    source_docs: list[str] = []

    for meta in metadatas:
        if meta.get("file_name"):
            source_docs.append(meta["file_name"])
        if meta.get("action_buttons") and not action_buttons:
            try:
                raw = ast.literal_eval(meta["action_buttons"])
                action_buttons = [ActionButton(**b) for b in raw if isinstance(b, dict)]
            except Exception:
                pass
        if meta.get("questions") and not suggested_questions:
            try:
                raw = ast.literal_eval(meta["questions"])
                suggested_questions = [
                    SuggestedQuestion(id=f"{module}_{i:03d}", text=q)
                    for i, q in enumerate(raw)
                    if isinstance(q, str)
                ]
            except Exception:
                pass

    return QueryResponse(
        answer_html=answer_html,
        action_buttons=action_buttons,
        suggested_questions=suggested_questions[:3],
        fallback_to_ticket=False,
        source_docs=list(set(source_docs)),
    )
