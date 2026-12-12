"""Game configuration values."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GameConfig:
    """Global configuration for the game runtime."""

    screen_width: int = 800
    screen_height: int = 600
    target_fps: int = 60
    window_title: str = "Space Invaders"
    database_path: Path = Path("data/space_invaders.db")
    player_lives: int = 3
    enemy_rows: int = 4
    enemy_columns: int = 8
    enemy_horizontal_gap: int = 20
    enemy_vertical_gap: int = 18
    enemy_start_x: int = 80
    enemy_start_y: int = 80
    background_color: tuple[int, int, int] = (10, 10, 28)
    player_color: tuple[int, int, int] = (40, 225, 120)
    enemy_color: tuple[int, int, int] = (225, 80, 90)
    player_projectile_color: tuple[int, int, int] = (255, 255, 255)
    enemy_projectile_color: tuple[int, int, int] = (245, 190, 70)
    asset_root_candidates: tuple[Path, ...] = (
        Path(".ia/assets"),
        Path(".ai/assets"),
    )
