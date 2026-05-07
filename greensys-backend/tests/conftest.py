from unittest.mock import MagicMock, patch
import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def mock_startup_deps():
    with (
        patch("app.rag.embedder.init_embedder"),
        patch("app.rag.vectorstore.init_chroma"),
        patch("app.db.connection.init_pool"),
        patch("app.rag.vectorstore._client", new=MagicMock()),
        patch("app.rag.embedder._model", new=MagicMock(
            encode=MagicMock(return_value=[0.1] * 384)
        )),
    ):
        yield


@pytest.fixture
def client(mock_startup_deps):
    from app.main import app
    with TestClient(app) as c:
        yield c
