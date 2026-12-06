
import sqlite3

DB_NAME = "student_tasks.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT NOT NULL,
                deadline TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                importance TEXT NOT NULL,
                duration INTEGER NOT NULL,
                status TEXT DEFAULT 'Pending'
            )
        """)


def add_task(title, subject, deadline, difficulty,
             importance, duration):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO tasks
            (title, subject, deadline, difficulty,
             importance, duration)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (title, subject, deadline, difficulty,
              importance, duration))


def get_tasks():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM tasks ORDER BY deadline, id"
        ).fetchall()
        return [dict(row) for row in rows]


def update_status(task_id, status):
    with get_connection() as conn:
        conn.execute(
            "UPDATE tasks SET status = ? WHERE id = ?",
            (status, task_id)
        )


def update_task(task_id, title, subject, deadline,
                difficulty, importance, duration):
    with get_connection() as conn:
        conn.execute("""
            UPDATE tasks
            SET title = ?, subject = ?, deadline = ?,
                difficulty = ?, importance = ?, duration = ?
            WHERE id = ?
        """, (title, subject, deadline, difficulty,
              importance, duration, task_id))


def delete_task(task_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
