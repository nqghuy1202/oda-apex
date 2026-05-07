from unittest.mock import patch, MagicMock
import pytest


def test_embed_returns_list():
    mock_model = MagicMock()
    mock_model.encode.return_value = [0.1, 0.2, 0.3]
    with patch("app.rag.embedder._model", mock_model):
        from app.rag.embedder import embed
        result = embed("test text")
    assert isinstance(result, list)


def test_embed_raises_if_not_initialized():
    with patch("app.rag.embedder._model", None):
        from app.rag.embedder import embed
        with pytest.raises(RuntimeError, match="not initialized"):
            embed("test")
