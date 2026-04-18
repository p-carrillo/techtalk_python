"""Score system."""


class ScoreSystem:
    """Apply score rules."""

    def __init__(self, points_per_enemy: int = 100) -> None:
        self.points_per_enemy = points_per_enemy

    def apply_enemy_hits(self, current_score: int, enemy_hits: int) -> int:
        if enemy_hits <= 0:
            return current_score
        return current_score + enemy_hits * self.points_per_enemy

