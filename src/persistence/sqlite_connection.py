"""SQLite connection and schema bootstrap."""

from pathlib import Path
import sqlite3


class SQLiteConnectionFactory:
    """Factory for SQLite connections with schema initialization support."""

    def __init__(self, database_path: Path) -> None:
        self.database_path = Path(database_path)

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_schema(self) -> None:
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        migration_path = Path(__file__).parent / "migrations" / "001_create_scores.sql"
        sql = migration_path.read_text(encoding="utf-8")
        with self.connect() as connection:
            connection.executescript(sql)
            connection.commit()

