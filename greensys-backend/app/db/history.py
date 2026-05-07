import logging
from datetime import datetime, timezone, timedelta

from app.db.connection import get_connection

logger = logging.getLogger(__name__)
VN_TZ = timezone(timedelta(hours=7))


def save_history(apex_user: str, question_text: str, answer_html: str):
    conn = get_connection()
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO GREENSYS_CHAT_HISTORY
               (APEX_USER, QUESTION_TEXT, ANSWER_HTML, CREATED_AT)
               VALUES (:1, :2, :3, :4)""",
            (apex_user, question_text, answer_html, datetime.now(VN_TZ)),
        )
        conn.commit()
        cursor.close()
    except Exception as e:
        logger.error(f"Failed to save history for {apex_user}: {e}")
    finally:
        conn.close()


def get_history(apex_user: str, limit: int = 20) -> list[dict]:
    conn = get_connection()
    if conn is None:
        return []
    try:
        cursor = conn.cursor()
        cursor.execute(
            """SELECT QUESTION_TEXT, ANSWER_HTML, CREATED_AT
               FROM GREENSYS_CHAT_HISTORY
               WHERE APEX_USER = :1
               ORDER BY CREATED_AT DESC
               FETCH FIRST :2 ROWS ONLY""",
            (apex_user, limit),
        )
        rows = cursor.fetchall()
        cursor.close()
        return [
            {
                "question_text": row[0],
                "answer_html": row[1],
                "created_at": row[2].isoformat() if row[2] else "",
            }
            for row in rows
        ]
    except Exception as e:
        logger.error(f"Failed to get history for {apex_user}: {e}")
        return []
    finally:
        conn.close()
