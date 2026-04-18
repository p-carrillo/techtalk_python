"""Score repository abstractions and SQLite implementation."""

from dataclasses import dataclass
from typing import Protocol

from src.persistence.sqlite_connection import SQLiteConnectionFactory


@dataclass(frozen=True)
class ScoreRecord:
    """Persisted score record."""

    score: int
    created_at: str


class ScoreRepository(Protocol):
    """Score persistence contract."""

    def save_score(self, score: int) -> None:
        """Persist a new score."""

    def get_high_score(self) -> int:
        """Return the highest stored score."""

    def list_top_scores(self, limit: int = 10) -> list[ScoreRecord]:
        """Return top scores sorted descending."""


class SQLiteScoreRepository:
    """SQLite score repository."""

    def __init__(self, connection_factory: SQLiteConnectionFactory) -> None:
        self.connection_factory = connection_factory
        self.connection_factory.initialize_schema()

    def save_score(self, score: int) -> None:
        if score < 0:
            raise ValueError("score must be >= 0")
        with self.connection_factory.connect() as connection:
            connection.execute("INSERT INTO scores(score) VALUES (?)", (score,))
            connection.commit()

    def get_high_score(self) -> int:
        with self.connection_factory.connect() as connection:
            row = connection.execute(
                "SELECT COALESCE(MAX(score), 0) AS high_score FROM scores"
            ).fetchone()
        return int(row["high_score"])

    def list_top_scores(self, limit: int = 10) -> list[ScoreRecord]:
        with self.connection_factory.connect() as connection:
            rows = connection.execute(
                """
                SELECT score, created_at
                FROM scores
                ORDER BY score DESC, id ASC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [ScoreRecord(score=int(row["score"]), created_at=row["created_at"]) for row in rows]

