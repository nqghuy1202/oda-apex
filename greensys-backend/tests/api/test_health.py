from unittest.mock import patch, AsyncMock, MagicMock
import httpx


def test_health_ollama_ok(client):
    mock_resp = MagicMock(status_code=200)
    with patch("app.api.routes.health.httpx.AsyncClient") as mock_client:
        mock_client.return_value.__aenter__ = AsyncMock(
            return_value=MagicMock(get=AsyncMock(return_value=mock_resp))
        )
        mock_client.return_value.__aexit__ = AsyncMock(return_value=False)
        with patch("app.api.routes.health.get_collection"):
            response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert "status" in body
    assert "ollama" in body
    assert "chroma" in body


def test_health_ollama_down(client):
    with patch("app.api.routes.health.httpx.AsyncClient") as mock_client:
        mock_client.return_value.__aenter__ = AsyncMock(
            side_effect=httpx.ConnectError("refused")
        )
        mock_client.return_value.__aexit__ = AsyncMock(return_value=False)
        with patch("app.api.routes.health.get_collection"):
            response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["ollama"] == "error"
    assert response.json()["status"] == "degraded"
