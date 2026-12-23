
import sqlite3
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "tasks.db"
JSON_PATH = BASE_DIR / "tasks.json"


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Create database and table
def init_db():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL COLLATE NOCASE UNIQUE,
            completed INTEGER DEFAULT 0
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS migrations (
            migration_name TEXT PRIMARY KEY
        )
    """)

    # Migrate existing JSON tasks only once
    migration = connection.execute(
        "SELECT migration_name FROM migrations WHERE migration_name = ?",
        ("json_to_sqlite",)
    ).fetchone()

    if migration is None:

        if JSON_PATH.exists():

            with open(JSON_PATH, "r", encoding="utf-8") as file:
                old_tasks = json.load(file)

            for task in old_tasks:

                task_name = task["name"].strip()

                if task_name:
                    completed = 1 if task["completed"] else 0

                    connection.execute(
                        """
                        INSERT OR IGNORE INTO tasks (name, completed)
                        VALUES (?, ?)
                        """,
                        (task_name, completed)
                    )

        connection.execute(
            "INSERT INTO migrations (migration_name) VALUES (?)",
            ("json_to_sqlite",)
        )

    connection.commit()
    connection.close()


# Add a task
def add_task(task_name):

    connection = get_connection()

    try:
        connection.execute(
            "INSERT INTO tasks (name, completed) VALUES (?, ?)",
            (task_name, 0)
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# View all tasks
def get_tasks():

    connection = get_connection()

    try:
        tasks = connection.execute(
            "SELECT * FROM tasks ORDER BY id"
        ).fetchall()

        return tasks

    finally:
        connection.close()


# Complete a task
def complete_task(task_id):

    connection = get_connection()

    try:
        task = connection.execute(
            "SELECT completed FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if task is None:
            return "not_found"

        if task["completed"]:
            return "already_completed"

        connection.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )

        connection.commit()
        return "success"

    finally:
        connection.close()


# Delete a task
def delete_task(task_id):

    connection = get_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


# Get task summary
def get_summary():

    connection = get_connection()

    try:
        summary = connection.execute("""
            SELECT
                COUNT(*) AS total,
                COALESCE(SUM(completed), 0) AS completed
            FROM tasks
        """).fetchone()

        total = summary["total"]
        completed = summary["completed"]
        pending = total - completed

        return total, completed, pending

    finally:
        connection.close()
