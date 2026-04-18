from src.core.config import GameConfig
from src.scenes.game_over_scene import GameOverScene
from src.scenes.gameplay_scene import GameplayScene
from src.scenes.menu_scene import MenuScene
from src.systems.input_system import InputState


def test_menu_scene_moves_to_gameplay() -> None:
    scene = MenuScene(GameConfig())
    scene.handle_input(InputState(start=True))

    result = scene.update(delta_seconds=0.016)

    assert result.next_scene == "gameplay"
    assert result.quit_requested is False


def test_gameplay_scene_moves_to_game_over_when_lives_are_zero() -> None:
    scene = GameplayScene(GameConfig())
    scene.player.lives = 0
    scene.handle_input(InputState())

    result = scene.update(delta_seconds=0.016)

    assert result.next_scene == "game_over"


def test_game_over_scene_moves_to_gameplay_on_restart() -> None:
    scene = GameOverScene(GameConfig(), score=120, high_score=300)
    scene.handle_input(InputState(restart=True))

    result = scene.update(delta_seconds=0.016)

    assert result.next_scene == "gameplay"

