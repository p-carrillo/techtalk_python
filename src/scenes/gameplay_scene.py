"""Gameplay scene."""

from __future__ import annotations

import random

from src.core.config import GameConfig
from src.entities.enemy import Enemy
from src.entities.player import Player
from src.entities.projectile import Projectile
from src.scenes.base_scene import BaseScene, SceneUpdate
from src.systems.collision_system import CollisionSystem
from src.systems.input_system import InputState
from src.systems.movement_system import MovementSystem
from src.systems.score_system import ScoreSystem


class GameplayScene(BaseScene):
    """Main gameplay scene."""

    name = "gameplay"

    def __init__(
        self,
        config: GameConfig,
        random_source: random.Random | None = None,
    ) -> None:
        self.config = config
        self.random_source = random_source or random.Random()

        self.player = Player(
            x=(config.screen_width - 48) / 2,
            y=config.screen_height - 70,
            lives=config.player_lives,
        )
        self.enemies = self._build_enemy_wave(level=1)
        self.projectiles: list[Projectile] = []
        self.score = 0
        self.level = 1

        self.enemy_direction = 1
        self.enemy_fire_timer = 0.0
        self.enemy_fire_interval = 1.0
        self._input_state = InputState()

        self.movement_system = MovementSystem()
        self.collision_system = CollisionSystem()
        self.score_system = ScoreSystem(points_per_enemy=100)
        self._sprite_keys = {
            "player": "player.default",
            "enemy": "enemy.basic.red",
            "projectile_player": "laser.player",
            "projectile_enemy": "laser.enemy",
            "hud_life": "hud.life",
        }

    def handle_input(self, input_state: InputState) -> None:
        self._input_state = input_state

    def update(self, delta_seconds: float) -> SceneUpdate:
        if self._input_state.quit:
            return SceneUpdate(quit_requested=True)

        if self.player.lives <= 0:
            return SceneUpdate(next_scene="game_over")

        self.player.update_cooldown(delta_seconds)
        self.movement_system.move_player(
            self.player,
            self._input_state,
            delta_seconds,
            self.config.screen_width,
        )

        if self._input_state.fire and self.player.can_shoot():
            self.projectiles.append(
                Projectile(
                    x=self.player.x + self.player.width / 2 - 3,
                    y=self.player.y - 14,
                    velocity_y=-520.0,
                    owner="player",
                )
            )
            self.player.register_shot()

        self.enemy_fire_timer += delta_seconds
        if self.enemy_fire_timer >= self.enemy_fire_interval:
            self.enemy_fire_timer = 0.0
            self._fire_enemy_projectile()

        self.enemy_direction = self.movement_system.update_enemy_formation(
            self.enemies,
            delta_seconds,
            self.enemy_direction,
            self.config.screen_width,
        )

        self.projectiles = self.movement_system.update_projectiles(
            self.projectiles,
            delta_seconds,
            self.config.screen_height,
        )

        collisions = self.collision_system.resolve(
            self.projectiles,
            self.enemies,
            self.player,
        )
        self.score = self.score_system.apply_enemy_hits(self.score, collisions.enemy_hits)
        self.projectiles = [projectile for projectile in self.projectiles if projectile.active]

        if self.collision_system.enemies_reached_player(self.enemies, self.player):
            self.player.lives = 0
            return SceneUpdate(next_scene="game_over")

        if self.player.lives <= 0:
            return SceneUpdate(next_scene="game_over")

        if not any(enemy.alive for enemy in self.enemies):
            self._start_next_level()

        return SceneUpdate()

    def render(self, render_system: object, render_context: dict[str, object]) -> None:
        render_system.render_gameplay(
            screen=render_context["screen"],
            pygame_module=render_context["pygame"],
            text_font=render_context["text_font"],
            config=self.config,
            player=self.player,
            enemies=self.enemies,
            projectiles=self.projectiles,
            score=self.score,
            high_score=int(render_context.get("high_score", 0)),
            level=self.level,
            asset_catalog=render_context.get("asset_catalog"),
            sprite_keys=self._sprite_keys,
        )

    def _build_enemy_wave(self, level: int) -> list[Enemy]:
        enemies: list[Enemy] = []
        speed = 70.0 + (level - 1) * 10.0
        for row in range(self.config.enemy_rows):
            for column in range(self.config.enemy_columns):
                x = self.config.enemy_start_x + column * (
                    36 + self.config.enemy_horizontal_gap
                )
                y = self.config.enemy_start_y + row * (
                    24 + self.config.enemy_vertical_gap
                )
                enemies.append(Enemy(x=x, y=y, speed=speed))
        return enemies

    def _fire_enemy_projectile(self) -> None:
        living = [enemy for enemy in self.enemies if enemy.alive]
        if not living:
            return
        shooter = self.random_source.choice(living)
        self.projectiles.append(
            Projectile(
                x=shooter.x + shooter.width / 2 - 3,
                y=shooter.y + shooter.height,
                velocity_y=280.0 + (self.level - 1) * 15.0,
                owner="enemy",
            )
        )

    def _start_next_level(self) -> None:
        self.level += 1
        self.enemies = self._build_enemy_wave(level=self.level)
        self.enemy_direction = 1
        self.enemy_fire_interval = max(0.45, self.enemy_fire_interval - 0.08)
