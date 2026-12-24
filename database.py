
import sqlite3
import json
from pathlib import Path
from werkzeug.security import generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "tasks.db"
JSON_PATH = BASE_DIR / "tasks.json"


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create database and tables
def init_db():

    connection = get_connection()

    try:
        # Users table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL COLLATE NOCASE UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)

        # Check whether the old tasks table needs updating
        columns = connection.execute(
            "PRAGMA table_info(tasks)"
        ).fetchall()

        if columns:
            column_names = [column["name"] for column in columns]

            if "user_id" not in column_names:

                connection.execute(
                    "ALTER TABLE tasks RENAME TO tasks_legacy"
                )

                connection.execute("""
                    CREATE TABLE tasks (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        completed INTEGER DEFAULT 0,
                        user_id INTEGER,
                        FOREIGN KEY (user_id) REFERENCES users(id)
                    )
                """)

                connection.execute("""
                    INSERT INTO tasks (id, name, completed, user_id)
                    SELECT id, name, completed, NULL
                    FROM tasks_legacy
                """)

                connection.execute("DROP TABLE tasks_legacy")

        else:
            connection.execute("""
                CREATE TABLE tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    completed INTEGER DEFAULT 0,
                    user_id INTEGER,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)

        # Prevent duplicate tasks for the same user
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS unique_user_task
            ON tasks(user_id, name COLLATE NOCASE)
        """)

        # Migration tracking table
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

                        connection.execute("""
                            INSERT OR IGNORE INTO tasks
                            (name, completed, user_id)
                            VALUES (?, ?, NULL)
                        """, (task_name, completed))

            connection.execute(
                "INSERT INTO migrations (migration_name) VALUES (?)",
                ("json_to_sqlite",)
            )

        connection.commit()

    finally:
        connection.close()


# Register a new user
def create_user(username, password):

    connection = get_connection()

    try:
        password_hash = generate_password_hash(password)

        cursor = connection.execute("""
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
        """, (username, password_hash))

        user_id = cursor.lastrowid

        # Assign old tasks to the first registered user
        connection.execute("""
            UPDATE tasks
            SET user_id = ?
            WHERE user_id IS NULL
        """, (user_id,))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        connection.rollback()
        return False

    finally:
        connection.close()


# Find a user by username
def get_user_by_username(username):

    connection = get_connection()

    try:
        user = connection.execute("""
            SELECT * FROM users
            WHERE username = ?
        """, (username,)).fetchone()

        return user

    finally:
        connection.close()


# Add a task
def add_task(user_id, task_name):

    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO tasks (name, completed, user_id)
            VALUES (?, ?, ?)
        """, (task_name, 0, user_id))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# View tasks belonging to a user
def get_tasks(user_id):

    connection = get_connection()

    try:
        tasks = connection.execute("""
            SELECT * FROM tasks
            WHERE user_id = ?
            ORDER BY id
        """, (user_id,)).fetchall()

        return tasks

    finally:
        connection.close()


# Complete a task
def complete_task(user_id, task_id):

    connection = get_connection()

    try:
        task = connection.execute("""
            SELECT completed FROM tasks
            WHERE id = ? AND user_id = ?
        """, (task_id, user_id)).fetchone()

        if task is None:
            return "not_found"

        if task["completed"]:
            return "already_completed"

        connection.execute("""
            UPDATE tasks
            SET completed = 1
            WHERE id = ? AND user_id = ?
        """, (task_id, user_id))

        connection.commit()
        return "success"

    finally:
        connection.close()


# Delete a task
def delete_task(user_id, task_id):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            DELETE FROM tasks
            WHERE id = ? AND user_id = ?
        """, (task_id, user_id))

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


# Get task summary
def get_summary(user_id):

    connection = get_connection()

    try:
        summary = connection.execute("""
            SELECT
                COUNT(*) AS total,
                COALESCE(SUM(completed), 0) AS completed
            FROM tasks
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        total = summary["total"]
        completed = summary["completed"]
        pending = total - completed

        return total, completed, pending

    finally:
        connection.close()
