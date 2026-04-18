"""Projectile entity."""

from dataclasses import dataclass
from typing import Literal


ProjectileOwner = Literal["player", "enemy"]


@dataclass
class Projectile:
    """Mutable projectile state."""

    x: float
    y: float
    velocity_y: float
    owner: ProjectileOwner
    width: int = 6
    height: int = 14
    active: bool = True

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

    def update(self, delta_seconds: float) -> None:
        self.y += self.velocity_y * delta_seconds

