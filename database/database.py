import sqlite3
from pathlib import Path

import config


def get_connection():
    Path(config.DATABASE).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(config.DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    schema = Path(__file__).with_name("schema.sql")
    if not schema.exists():
        return
    with get_connection() as connection:
        connection.executescript(schema.read_text(encoding="utf-8"))
