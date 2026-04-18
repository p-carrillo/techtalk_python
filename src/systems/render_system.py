"""Render system backed by pygame primitives."""

from typing import Any

from src.entities.enemy import Enemy
from src.entities.player import Player
from src.entities.projectile import Projectile


class RenderSystem:
    """Render game objects to the screen."""

    @staticmethod
    def render_menu(
        screen: Any,
        pygame_module: Any,
        title_font: Any,
        text_font: Any,
        config: Any,
    ) -> None:
        screen.fill(config.background_color)
        title = title_font.render("SPACE INVADERS", True, (255, 255, 255))
        play = text_font.render("Press ENTER to start", True, (200, 210, 220))
        controls = text_font.render(
            "Move: A/D or arrows | Shoot: SPACE | Exit: ESC",
            True,
            (170, 180, 200),
        )

        RenderSystem._blit_centered(screen, title, config.screen_height // 3)
        RenderSystem._blit_centered(screen, play, config.screen_height // 2)
        RenderSystem._blit_centered(screen, controls, config.screen_height // 2 + 50)

        pygame_module.display.set_caption(config.window_title)

    @staticmethod
    def render_gameplay(
        screen: Any,
        pygame_module: Any,
        text_font: Any,
        config: Any,
        player: Player,
        enemies: list[Enemy],
        projectiles: list[Projectile],
        score: int,
        high_score: int,
        level: int,
    ) -> None:
        screen.fill(config.background_color)

        pygame_module.draw.rect(
            screen,
            config.player_color,
            pygame_module.Rect(player.x, player.y, player.width, player.height),
        )

        for enemy in enemies:
            if not enemy.alive:
                continue
            pygame_module.draw.rect(
                screen,
                config.enemy_color,
                pygame_module.Rect(enemy.x, enemy.y, enemy.width, enemy.height),
            )

        for projectile in projectiles:
            color = (
                config.player_projectile_color
                if projectile.owner == "player"
                else config.enemy_projectile_color
            )
            pygame_module.draw.rect(
                screen,
                color,
                pygame_module.Rect(
                    projectile.x,
                    projectile.y,
                    projectile.width,
                    projectile.height,
                ),
            )

        hud = text_font.render(
            f"Score: {score}   High Score: {high_score}   Lives: {player.lives}   Level: {level}",
            True,
            (245, 245, 245),
        )
        screen.blit(hud, (20, 16))

    @staticmethod
    def render_game_over(
        screen: Any,
        title_font: Any,
        text_font: Any,
        config: Any,
        score: int,
        high_score: int,
    ) -> None:
        screen.fill(config.background_color)
        game_over = title_font.render("GAME OVER", True, (255, 255, 255))
        score_text = text_font.render(f"Score: {score}", True, (235, 235, 235))
        high_score_text = text_font.render(
            f"High Score: {high_score}",
            True,
            (235, 235, 235),
        )
        retry_text = text_font.render("Press ENTER to play again", True, (190, 200, 215))

        RenderSystem._blit_centered(screen, game_over, config.screen_height // 3)
        RenderSystem._blit_centered(screen, score_text, config.screen_height // 2)
        RenderSystem._blit_centered(screen, high_score_text, config.screen_height // 2 + 42)
        RenderSystem._blit_centered(screen, retry_text, config.screen_height // 2 + 92)

    @staticmethod
    def _blit_centered(screen: Any, text_surface: Any, y: int) -> None:
        x = (screen.get_width() - text_surface.get_width()) // 2
        screen.blit(text_surface, (x, y))

