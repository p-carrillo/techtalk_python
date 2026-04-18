"""Input mapping system."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class InputState:
    """Current input state for one frame."""

    move_left: bool = False
    move_right: bool = False
    fire: bool = False
    start: bool = False
    restart: bool = False
    quit: bool = False


class InputSystem:
    """Map framework events to game input state."""

    @staticmethod
    def from_pygame(
        pygame_module: Any,
        events: list[Any],
        pressed_keys: Any,
    ) -> InputState:
        start = False
        restart = False
        quit_requested = False

        for event in events:
            if event.type == pygame_module.QUIT:
                quit_requested = True
            elif event.type == pygame_module.KEYDOWN:
                if event.key in (pygame_module.K_RETURN,):
                    start = True
                    restart = True
                if event.key == pygame_module.K_ESCAPE:
                    quit_requested = True

        move_left = bool(
            pressed_keys[pygame_module.K_LEFT] or pressed_keys[pygame_module.K_a]
        )
        move_right = bool(
            pressed_keys[pygame_module.K_RIGHT] or pressed_keys[pygame_module.K_d]
        )
        fire = bool(pressed_keys[pygame_module.K_SPACE])

        return InputState(
            move_left=move_left,
            move_right=move_right,
            fire=fire,
            start=start,
            restart=restart,
            quit=quit_requested,
        )

