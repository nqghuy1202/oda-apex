from unittest.mock import patch


SAMPLE_MD = """---
title: "Test doc"
module: san_xuat
questions:
  - "Test question?"
action_buttons:
  - label: "Test"
    apex_url: "/f?p=100:1::"
---
# Test content
This is a test document.
"""


def test_ingest_unauthorized(client):
    response = client.post(
        "/api/v1/documents/ingest",
        json={"module": "san_xuat", "file_name": "test.md", "content": SAMPLE_MD},
        headers={"X-Admin-Key": "wrong-key"},
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "UNAUTHORIZED"


def test_ingest_success(client):
    with (
        patch("app.api.routes.ingest.process_document", return_value=[{"id": "x"}]),
        patch("app.api.routes.ingest.upsert_chunks"),
    ):
        response = client.post(
            "/api/v1/documents/ingest",
            json={"module": "san_xuat", "file_name": "test.md", "content": SAMPLE_MD},
            headers={"X-Admin-Key": "change-me-in-production"},
        )
    assert response.status_code == 200
    assert response.json()["chunks_indexed"] == 1
