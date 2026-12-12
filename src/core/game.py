"""Main game runtime orchestration."""

from __future__ import annotations

from typing import Any

from src.assets.asset_catalog import AssetCatalog
from src.core.asset_runtime import resolve_asset_runtime
from src.core.config import GameConfig
from src.core.game_loop import GameLoop
from src.persistence.sqlite_connection import SQLiteConnectionFactory
from src.repositories.score_repository import ScoreRepository, SQLiteScoreRepository
from src.scenes.base_scene import BaseScene
from src.scenes.game_over_scene import GameOverScene
from src.scenes.gameplay_scene import GameplayScene
from src.scenes.menu_scene import MenuScene
from src.systems.input_system import InputSystem
from src.systems.render_system import RenderSystem


class SpaceInvadersGame:
    """Runtime entry point for the game."""

    def __init__(
        self,
        config: GameConfig | None = None,
        score_repository: ScoreRepository | None = None,
    ) -> None:
        self.config = config or GameConfig()
        self.score_repository: ScoreRepository = score_repository or SQLiteScoreRepository(
            SQLiteConnectionFactory(self.config.database_path)
        )
        self.input_system = InputSystem()
        self.render_system = RenderSystem()
        self.game_loop = GameLoop(target_fps=self.config.target_fps)
        self.asset_runtime = resolve_asset_runtime(self.config.asset_root_candidates)
        self.asset_catalog = AssetCatalog(self.asset_runtime.asset_root)
        self.high_score = self.score_repository.get_high_score()
        self.current_scene: BaseScene = MenuScene(self.config)

    def run(self) -> None:
        pygame_module = self._import_pygame()
        pygame_module.init()

        screen = pygame_module.display.set_mode(
            (self.config.screen_width, self.config.screen_height)
        )
        pygame_module.display.set_caption(self.config.window_title)
        title_font = pygame_module.font.SysFont("arial", 54)
        text_font = pygame_module.font.SysFont("arial", 28)
        clock = pygame_module.time.Clock()
        for warning in self.asset_runtime.warnings:
            print(f"[assets] {warning}")

        running = True
        while running:
            delta_seconds = self.game_loop.next_delta_seconds(clock.tick)
            events = pygame_module.event.get()
            pressed_keys = pygame_module.key.get_pressed()
            input_state = self.input_system.from_pygame(
                pygame_module=pygame_module,
                events=events,
                pressed_keys=pressed_keys,
            )

            self.current_scene.handle_input(input_state)
            scene_update = self.current_scene.update(delta_seconds)

            if scene_update.quit_requested:
                running = False
                continue

            if scene_update.next_scene is not None:
                self._change_scene(scene_update.next_scene)

            self.current_scene.render(
                render_system=self.render_system,
                render_context={
                    "screen": screen,
                    "pygame": pygame_module,
                    "title_font": title_font,
                    "text_font": text_font,
                    "high_score": self.high_score,
                    "asset_catalog": self.asset_catalog,
                },
            )
            pygame_module.display.flip()

        pygame_module.quit()

    def _change_scene(self, scene_name: str) -> None:
        if scene_name == "menu":
            self.current_scene = MenuScene(self.config)
            return

        if scene_name == "gameplay":
            self.current_scene = GameplayScene(self.config)
            return

        if scene_name == "game_over":
            if not isinstance(self.current_scene, GameplayScene):
                self.current_scene = MenuScene(self.config)
                return

            final_score = self.current_scene.score
            self.score_repository.save_score(final_score)
            self.high_score = max(self.high_score, self.score_repository.get_high_score())
            self.current_scene = GameOverScene(
                config=self.config,
                score=final_score,
                high_score=self.high_score,
            )
            return

        raise ValueError(f"Unknown scene name: {scene_name}")

    @staticmethod
    def _import_pygame() -> Any:
        try:
            import pygame  # type: ignore
        except ImportError as exc:
            raise RuntimeError(
                "pygame no esta instalado. Ejecuta `pip install -r requirements.txt`."
            ) from exc
        return pygame
