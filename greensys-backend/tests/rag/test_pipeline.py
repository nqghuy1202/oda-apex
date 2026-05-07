from unittest.mock import patch, AsyncMock, MagicMock
import pytest


@pytest.mark.asyncio
async def test_pipeline_returns_fallback_when_no_docs():
    with (
        patch("app.rag.pipeline.embed", return_value=[0.1] * 384),
        patch("app.rag.pipeline.search", return_value={
            "documents": [[]], "metadatas": [[]], "distances": [[1.0]]
        }),
        patch("app.rag.pipeline._no_context_message", "<p>Không tìm thấy.</p>"),
        patch("app.rag.pipeline._rag_prompt", "Prompt: {context} Q: {question}"),
    ):
        from app.rag.pipeline import run_rag_pipeline
        result = await run_rag_pipeline("Unknown question?", "san_xuat")

    assert result.fallback_to_ticket is True
    assert result.action_buttons == []


@pytest.mark.asyncio
async def test_pipeline_returns_answer_when_context_found():
    mock_meta = {
        "file_name": "test.md",
        "action_buttons": "[{'label': 'Test', 'apex_url': '/f?p=1:1::'}]",
        "questions": "['Related question?']",
    }
    with (
        patch("app.rag.pipeline.embed", return_value=[0.1] * 384),
        patch("app.rag.pipeline.search", return_value={
            "documents": [["Context text"]],
            "metadatas": [[mock_meta]],
            "distances": [[0.1]],
        }),
        patch("app.rag.pipeline.generate", new=AsyncMock(return_value="<ol><li>Step</li></ol>")),
        patch("app.rag.pipeline._rag_prompt", "Context: {context}\nQ: {question}"),
        patch("app.rag.pipeline._no_context_message", "<p>Fallback</p>"),
    ):
        from app.rag.pipeline import run_rag_pipeline
        result = await run_rag_pipeline("How to create a production order?", "san_xuat")

    assert result.fallback_to_ticket is False
    assert "<ol>" in result.answer_html
