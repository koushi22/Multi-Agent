import sqlite3
from sqlite3 import Connection
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

DB_PATH = "database.db"


def get_connection() -> Connection:
    """Return a SQLite connection using the configured database path."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_db() -> None:
    """Create the database schema if it does not already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            learning_goal TEXT,
            created_at TEXT NOT NULL
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            answers TEXT,
            score INTEGER,
            skill_level TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS learning_paths (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            recommended_topics TEXT,
            roadmap TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            completed_topics TEXT,
            progress_percentage REAL,
            quiz_scores TEXT,
            streak INTEGER DEFAULT 0,
            updated_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """
    )

    conn.commit()
    conn.close()


def execute_query(query: str, params: Tuple[Any, ...] = ()) -> sqlite3.Cursor:
    """Execute a write query against the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    return cursor


def fetch_one(query: str, params: Tuple[Any, ...] = ()) -> Optional[sqlite3.Row]:
    """Fetch a single row from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    return cursor.fetchone()


def fetch_all(query: str, params: Tuple[Any, ...] = ()) -> List[sqlite3.Row]:
    """Fetch multiple rows from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    return cursor.fetchall()


def create_user(name: str, email: str, password: str, learning_goal: str) -> int:
    """Insert a new user and return the generated user id."""
    created_at = datetime.utcnow().isoformat()
    cursor = execute_query(
        "INSERT INTO users (name, email, password, learning_goal, created_at) VALUES (?, ?, ?, ?, ?)",
        (name, email, password, learning_goal, created_at),
    )
    return cursor.lastrowid


def get_user_by_email(email: str) -> Optional[sqlite3.Row]:
    """Fetch a single user row matching the email."""
    return fetch_one("SELECT * FROM users WHERE email = ?", (email,))


def get_user_by_id(user_id: int) -> Optional[sqlite3.Row]:
    """Fetch a single user row by user id."""
    return fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))


def save_assessment(user_id: int, answers: str, score: int, skill_level: str) -> int:
    """Save assessment results for a user."""
    created_at = datetime.utcnow().isoformat()
    cursor = execute_query(
        "INSERT INTO assessments (user_id, answers, score, skill_level, created_at) VALUES (?, ?, ?, ?, ?)",
        (user_id, answers, score, skill_level, created_at),
    )
    return cursor.lastrowid


def get_latest_assessment(user_id: int) -> Optional[sqlite3.Row]:
    """Return the most recent assessment for a user."""
    return fetch_one(
        "SELECT * FROM assessments WHERE user_id = ? ORDER BY created_at DESC LIMIT 1",
        (user_id,),
    )


def save_learning_path(user_id: int, recommended_topics: str, roadmap: str) -> int:
    """Save generated learning path data."""
    created_at = datetime.utcnow().isoformat()
    cursor = execute_query(
        "INSERT INTO learning_paths (user_id, recommended_topics, roadmap, created_at) VALUES (?, ?, ?, ?, ?)",
        (user_id, recommended_topics, roadmap, created_at, created_at),
    )
    return cursor.lastrowid


def save_progress(user_id: int, completed_topics: str, progress_percentage: float, quiz_scores: str, streak: int) -> int:
    """Save or update progress data for a user."""
    updated_at = datetime.utcnow().isoformat()
    cursor = execute_query(
        "INSERT INTO progress (user_id, completed_topics, progress_percentage, quiz_scores, streak, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
        (user_id, completed_topics, progress_percentage, quiz_scores, streak, updated_at),
    )
    return cursor.lastrowid


def get_progress(user_id: int) -> Optional[sqlite3.Row]:
    """Return progress data for a user."""
    return fetch_one("SELECT * FROM progress WHERE user_id = ? ORDER BY updated_at DESC LIMIT 1", (user_id,))


def add_chat_message(user_id: int, role: str, message: str) -> int:
    """Store a chat message in the history table."""
    timestamp = datetime.utcnow().isoformat()
    cursor = execute_query(
        "INSERT INTO chat_history (user_id, role, message, timestamp) VALUES (?, ?, ?, ?)",
        (user_id, role, message, timestamp),
    )
    return cursor.lastrowid


def get_chat_history(user_id: int) -> List[sqlite3.Row]:
    """Fetch chat history for a user in chronological order."""
    return fetch_all("SELECT * FROM chat_history WHERE user_id = ? ORDER BY timestamp", (user_id,))
