"""Enemy entity."""

from dataclasses import dataclass


@dataclass
class Enemy:
    """Mutable enemy state."""

    x: float
    y: float
    width: int = 36
    height: int = 24
    speed: float = 75.0
    alive: bool = True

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

