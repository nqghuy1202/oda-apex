from unittest.mock import patch, AsyncMock
from app.schemas import QueryResponse, ActionButton, SuggestedQuestion


MOCK_RESPONSE = QueryResponse(
    answer_html="<ol><li>Bước 1</li></ol>",
    action_buttons=[ActionButton(label="Tạo định mức", apex_url="/f?p=100:1::")],
    suggested_questions=[SuggestedQuestion(id="sx_001", text="Câu hỏi liên quan?")],
    fallback_to_ticket=False,
    source_docs=["quy_trinh_nhap_sx.md"],
)


def test_query_success(client):
    with patch(
        "app.api.routes.query.run_rag_pipeline",
        new=AsyncMock(return_value=MOCK_RESPONSE),
    ):
        response = client.post(
            "/api/v1/query",
            json={
                "question_id": "sx_001",
                "question_text": "Cách tạo phiếu nhập sản xuất?",
                "module": "san_xuat",
                "apex_user": "TEST.USER",
            },
            headers={"X-Apex-User": "TEST.USER"},
        )
    assert response.status_code == 200
    body = response.json()
    assert "answer_html" in body
    assert body["fallback_to_ticket"] is False


def test_query_llm_timeout(client):
    from app.llm.ollama import OllamaTimeoutError
    with patch(
        "app.api.routes.query.run_rag_pipeline",
        new=AsyncMock(side_effect=OllamaTimeoutError()),
    ):
        response = client.post(
            "/api/v1/query",
            json={
                "question_id": "sx_001",
                "question_text": "Test?",
                "module": "san_xuat",
                "apex_user": "TEST.USER",
            },
        )
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "LLM_TIMEOUT"
