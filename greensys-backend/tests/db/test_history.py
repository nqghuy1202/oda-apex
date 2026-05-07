from unittest.mock import patch, MagicMock


def test_save_history_skips_when_no_pool():
    with patch("app.db.history.get_connection", return_value=None):
        from app.db.history import save_history
        save_history("TEST.USER", "Question?", "<p>Answer</p>")
        # Should not raise


def test_get_history_returns_empty_when_no_pool():
    with patch("app.db.history.get_connection", return_value=None):
        from app.db.history import get_history
        result = get_history("TEST.USER")
    assert result == []


def test_get_history_returns_records():
    from datetime import datetime, timezone
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = [
        ("Question?", "<p>Answer</p>", datetime(2026, 5, 7, tzinfo=timezone.utc))
    ]
    with patch("app.db.history.get_connection", return_value=mock_conn):
        from app.db.history import get_history
        result = get_history("TEST.USER")
    assert len(result) == 1
    assert result[0]["question_text"] == "Question?"
