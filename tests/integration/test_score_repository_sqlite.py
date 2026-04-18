from pathlib import Path

import pytest

from src.persistence.sqlite_connection import SQLiteConnectionFactory
from src.repositories.score_repository import SQLiteScoreRepository


def test_sqlite_repository_persists_scores(tmp_path: Path) -> None:
    db_path = tmp_path / "scores.db"
    repository = SQLiteScoreRepository(SQLiteConnectionFactory(db_path))

    repository.save_score(120)
    repository.save_score(400)
    repository.save_score(260)

    assert repository.get_high_score() == 400
    assert [record.score for record in repository.list_top_scores(limit=2)] == [400, 260]


def test_sqlite_repository_rejects_negative_scores(tmp_path: Path) -> None:
    db_path = tmp_path / "scores.db"
    repository = SQLiteScoreRepository(SQLiteConnectionFactory(db_path))

    with pytest.raises(ValueError):
        repository.save_score(-1)

