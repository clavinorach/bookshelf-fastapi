"""Small DB-API adapter: SQLite by default, optional MySQL/MariaDB."""

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path


def backend() -> str:
    value = os.getenv("BOOKSHELF_DB_BACKEND", "sqlite").lower()
    if value not in {"sqlite", "mysql"}:
        raise RuntimeError("BOOKSHELF_DB_BACKEND must be sqlite or mysql")
    return value


def get_connection():
    if backend() == "sqlite":
        connection = sqlite3.connect(os.getenv("BOOKSHELF_SQLITE_PATH", "bookshelf.db"))
        connection.row_factory = sqlite3.Row
        return connection

    # Only users selecting the optional MySQL backend need this dependency.
    import mysql.connector

    return mysql.connector.connect(
        host=os.getenv("BOOKSHELF_MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("BOOKSHELF_MYSQL_PORT", "3306")),
        user=os.environ["BOOKSHELF_MYSQL_USER"],
        password=os.environ["BOOKSHELF_MYSQL_PASSWORD"],
        database=os.getenv("BOOKSHELF_MYSQL_DATABASE", "perpustakaan"),
    )


@contextmanager
def transaction():
    connection = get_connection()
    cursor = None
    try:
        cursor = connection.cursor(dictionary=True) if backend() == "mysql" else connection.cursor()
        yield cursor
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


def execute(cursor, statement, params=()):
    """Convert our fixed query placeholders for the selected driver."""
    if backend() == "mysql":
        statement = statement.replace("?", "%s")
    cursor.execute(statement, params)


def initialize_database():
    # MySQL installations explicitly import sql/mysql_schema.sql first.
    if backend() != "sqlite":
        return
    schema = Path(__file__).resolve().parents[1] / "sql" / "sqlite_schema.sql"
    with transaction() as cursor:
        cursor.executescript(schema.read_text(encoding="utf-8-sig"))
