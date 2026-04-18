from src.systems.score_system import ScoreSystem


def test_apply_enemy_hits_adds_points() -> None:
    system = ScoreSystem(points_per_enemy=100)

    updated = system.apply_enemy_hits(current_score=250, enemy_hits=3)

    assert updated == 550


def test_apply_enemy_hits_ignores_non_positive_hits() -> None:
    system = ScoreSystem(points_per_enemy=100)

    assert system.apply_enemy_hits(current_score=250, enemy_hits=0) == 250
    assert system.apply_enemy_hits(current_score=250, enemy_hits=-3) == 250

