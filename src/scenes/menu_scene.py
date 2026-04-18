"""Menu scene."""

from src.scenes.base_scene import BaseScene, SceneUpdate
from src.systems.input_system import InputState


class MenuScene(BaseScene):
    """Main menu scene."""

    name = "menu"

    def __init__(self, config: object) -> None:
        self.config = config
        self._input_state = InputState()

    def handle_input(self, input_state: InputState) -> None:
        self._input_state = input_state

    def update(self, delta_seconds: float) -> SceneUpdate:
        del delta_seconds
        if self._input_state.quit:
            return SceneUpdate(quit_requested=True)
        if self._input_state.start or self._input_state.fire:
            return SceneUpdate(next_scene="gameplay")
        return SceneUpdate()

    def render(self, render_system: object, render_context: dict[str, object]) -> None:
        render_system.render_menu(
            screen=render_context["screen"],
            pygame_module=render_context["pygame"],
            title_font=render_context["title_font"],
            text_font=render_context["text_font"],
            config=self.config,
        )

