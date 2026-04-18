"""Player entity."""

from dataclasses import dataclass


@dataclass
class Player:
    """Mutable player state."""

    x: float
    y: float
    width: int = 48
    height: int = 28
    speed: float = 360.0
    lives: int = 3
    shoot_cooldown: float = 0.35
    shoot_timer: float = 0.0

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.height

    def update_cooldown(self, delta_seconds: float) -> None:
        self.shoot_timer = max(0.0, self.shoot_timer - delta_seconds)

    def can_shoot(self) -> bool:
        return self.shoot_timer <= 0.0

    def register_shot(self) -> None:
        self.shoot_timer = self.shoot_cooldown

    def take_hit(self) -> None:
        self.lives = max(0, self.lives - 1)

