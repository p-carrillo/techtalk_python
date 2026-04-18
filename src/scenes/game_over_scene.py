"""Game over scene."""

from src.scenes.base_scene import BaseScene, SceneUpdate
from src.systems.input_system import InputState


class GameOverScene(BaseScene):
    """Scene shown when player loses."""

    name = "game_over"

    def __init__(self, config: object, score: int, high_score: int) -> None:
        self.config = config
        self.score = score
        self.high_score = high_score
        self._input_state = InputState()

    def handle_input(self, input_state: InputState) -> None:
        self._input_state = input_state

    def update(self, delta_seconds: float) -> SceneUpdate:
        del delta_seconds
        if self._input_state.quit:
            return SceneUpdate(quit_requested=True)
        if self._input_state.restart or self._input_state.start:
            return SceneUpdate(next_scene="gameplay")
        return SceneUpdate()

    def render(self, render_system: object, render_context: dict[str, object]) -> None:
        render_system.render_game_over(
            screen=render_context["screen"],
            title_font=render_context["title_font"],
            text_font=render_context["text_font"],
            config=self.config,
            score=self.score,
            high_score=self.high_score,
        )

