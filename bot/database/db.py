import json
import sqlite3
from datetime import datetime
from typing import Any, Optional
from config import DB_PATH


def _get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """SQLite ma'lumotlar bazasi jadvallarini yaratadi."""
    with _get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                full_name TEXT NOT NULL,
                age INTEGER,
                interests TEXT DEFAULT 'Belgilanmagan',
                has_taken_test INTEGER DEFAULT 0,
                top_careers_json TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS quiz_sessions (
                telegram_id INTEGER PRIMARY KEY,
                current_index INTEGER DEFAULT 0,
                answers_json TEXT DEFAULT '{}',
                updated_at TEXT NOT NULL,
                FOREIGN KEY (telegram_id) REFERENCES users (telegram_id)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER NOT NULL,
                answers_json TEXT NOT NULL,
                top_careers_json TEXT NOT NULL,
                scores_json TEXT NOT NULL,
                completed_at TEXT NOT NULL,
                FOREIGN KEY (telegram_id) REFERENCES users (telegram_id)
            )
            """
        )
        conn.commit()


def ensure_user(telegram_id: int, default_name: str) -> None:
    """Foydalanuvchi bazada yo'q bo'lsa yaratadi."""
    now = datetime.now().isoformat(timespec="seconds")
    clean_name = (default_name or "Foydalanuvchi").strip()[:80]
    with _get_connection() as conn:
        existing = conn.execute(
            "SELECT telegram_id FROM users WHERE telegram_id = ?",
            (telegram_id,),
        ).fetchone()
        if not existing:
            conn.execute(
                """
                INSERT INTO users (telegram_id, full_name, age, interests, has_taken_test, created_at, updated_at)
                VALUES (?, ?, NULL, 'Belgilanmagan', 0, ?, ?)
                """,
                (telegram_id, clean_name, now, now),
            )
            conn.commit()


def get_user_profile(telegram_id: int) -> Optional[dict[str, Any]]:
    """Foydalanuvchi profilini qaytaradi."""
    with _get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE telegram_id = ?",
            (telegram_id,),
        ).fetchone()
        if not row:
            return None
        top_careers = []
        if row["top_careers_json"]:
            try:
                top_careers = json.loads(row["top_careers_json"])
            except json.JSONDecodeError:
                top_careers = []
        return {
            "telegram_id": row["telegram_id"],
            "full_name": row["full_name"],
            "age": row["age"],
            "interests": row["interests"] or "Belgilanmagan",
            "has_taken_test": bool(row["has_taken_test"]),
            "top_careers": top_careers,
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
        }


def update_user_profile(
    telegram_id: int,
    full_name: Optional[str] = None,
    age: Optional[int] = ...,
    interests: Optional[str] = None,
) -> None:
    """Foydalanuvchi profil ma'lumotlarini yangilaydi."""
    now = datetime.now().isoformat(timespec="seconds")
    fields = ["updated_at = ?"]
    params: list[Any] = [now]

    if full_name is not None:
        fields.append("full_name = ?")
        params.append(full_name.strip()[:80])

    if age is not ...:
        fields.append("age = ?")
        params.append(age)

    if interests is not None:
        fields.append("interests = ?")
        params.append(interests.strip()[:200])

    params.append(telegram_id)
    query = f"UPDATE users SET {', '.join(fields)} WHERE telegram_id = ?"
    with _get_connection() as conn:
        conn.execute(query, params)
        conn.commit()


def save_quiz_progress(telegram_id: int, current_index: int, answers: dict[str, int]) -> None:
    """Test jarayonidagi joriy holatni saqlaydi."""
    now = datetime.now().isoformat(timespec="seconds")
    answers_json = json.dumps(answers, ensure_ascii=False)
    with _get_connection() as conn:
        conn.execute(
            """
            INSERT INTO quiz_sessions (telegram_id, current_index, answers_json, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET
                current_index = excluded.current_index,
                answers_json = excluded.answers_json,
                updated_at = excluded.updated_at
            """,
            (telegram_id, current_index, answers_json, now),
        )
        conn.commit()


def get_quiz_progress(telegram_id: int) -> Optional[dict[str, Any]]:
    """Tugallanmagan test holatini olib keladi."""
    with _get_connection() as conn:
        row = conn.execute(
            "SELECT current_index, answers_json FROM quiz_sessions WHERE telegram_id = ?",
            (telegram_id,),
        ).fetchone()
        if not row:
            return None
        try:
            answers = json.loads(row["answers_json"] or "{}")
        except json.JSONDecodeError:
            answers = {}
        return {
            "current_index": row["current_index"],
            "answers": answers,
        }


def clear_quiz_progress(telegram_id: int) -> None:
    """Test sessiyasini tozalaydi."""
    with _get_connection() as conn:
        conn.execute("DELETE FROM quiz_sessions WHERE telegram_id = ?", (telegram_id,))
        conn.commit()


def save_quiz_result(
    telegram_id: int,
    answers: dict[str, int],
    top_careers: list[dict[str, Any]],
    scores: dict[str, int],
) -> None:
    """Yakuniy test natijasini tarixga va foydalanuvchi profiliga saqlaydi."""
    now = datetime.now().isoformat(timespec="seconds")
    answers_json = json.dumps(answers, ensure_ascii=False)
    top_careers_json = json.dumps(top_careers, ensure_ascii=False)
    scores_json = json.dumps(scores, ensure_ascii=False)

    with _get_connection() as conn:
        conn.execute(
            """
            INSERT INTO quiz_results (telegram_id, answers_json, top_careers_json, scores_json, completed_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (telegram_id, answers_json, top_careers_json, scores_json, now),
        )
        conn.execute(
            """
            UPDATE users
            SET has_taken_test = 1,
                top_careers_json = ?,
                updated_at = ?
            WHERE telegram_id = ?
            """,
            (top_careers_json, now, telegram_id),
        )
        conn.execute("DELETE FROM quiz_sessions WHERE telegram_id = ?", (telegram_id,))
        conn.commit()
