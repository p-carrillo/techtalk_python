"""Game loop helpers."""

from collections.abc import Callable


class GameLoop:
    """Keeps a fixed maximum delta time for deterministic updates."""

    def __init__(self, target_fps: int, max_delta_seconds: float = 0.05) -> None:
        self.target_fps = target_fps
        self.max_delta_seconds = max_delta_seconds

    def next_delta_seconds(self, tick_fn: Callable[[int], int]) -> float:
        """Return a capped frame delta based on a clock tick function."""
        milliseconds = tick_fn(self.target_fps)
        return min(milliseconds / 1000.0, self.max_delta_seconds)

