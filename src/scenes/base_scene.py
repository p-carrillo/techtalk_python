"""Scene base contracts."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.systems.input_system import InputState


@dataclass(frozen=True)
class SceneUpdate:
    """Scene transition result for one update frame."""

    next_scene: str | None = None
    quit_requested: bool = False


class BaseScene(ABC):
    """Common interface for game scenes."""

    name: str

    @abstractmethod
    def handle_input(self, input_state: InputState) -> None:
        """Store input state for this frame."""

    @abstractmethod
    def update(self, delta_seconds: float) -> SceneUpdate:
        """Update scene state and request transitions if needed."""

    @abstractmethod
    def render(self, render_system: object, render_context: dict[str, object]) -> None:
        """Render current scene."""

