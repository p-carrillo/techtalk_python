"""Render system backed by pygame primitives."""

from typing import Any

from src.assets.asset_catalog import AssetCatalog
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
        asset_catalog: AssetCatalog | None = None,
        sprite_keys: dict[str, str] | None = None,
    ) -> None:
        keys = sprite_keys or {}

        # Layer 1: background.
        screen.fill(config.background_color)

        # Layer 2: entities.
        RenderSystem._draw_sprite_or_fallback(
            screen=screen,
            pygame_module=pygame_module,
            asset_catalog=asset_catalog,
            sprite_key=keys.get("player", "player.default"),
            x=player.x,
            y=player.y,
            width=player.width,
            height=player.height,
            fallback_color=config.player_color,
        )

        for enemy in enemies:
            if not enemy.alive:
                continue
            RenderSystem._draw_sprite_or_fallback(
                screen=screen,
                pygame_module=pygame_module,
                asset_catalog=asset_catalog,
                sprite_key=keys.get("enemy", "enemy.basic.red"),
                x=enemy.x,
                y=enemy.y,
                width=enemy.width,
                height=enemy.height,
                fallback_color=config.enemy_color,
            )

        for projectile in projectiles:
            sprite_key = (
                keys.get("projectile_player", "laser.player")
                if projectile.owner == "player"
                else keys.get("projectile_enemy", "laser.enemy")
            )
            color = (
                config.player_projectile_color
                if projectile.owner == "player"
                else config.enemy_projectile_color
            )
            RenderSystem._draw_sprite_or_fallback(
                screen=screen,
                pygame_module=pygame_module,
                asset_catalog=asset_catalog,
                sprite_key=sprite_key,
                x=projectile.x,
                y=projectile.y,
                width=projectile.width,
                height=projectile.height,
                fallback_color=color,
            )

        # Layer 3: effects (reserved for future effects render pass).

        # Layer 4: HUD.
        RenderSystem._draw_hud(
            screen=screen,
            pygame_module=pygame_module,
            text_font=text_font,
            asset_catalog=asset_catalog,
            score=score,
            high_score=high_score,
            level=level,
            lives=player.lives,
            life_key=keys.get("hud_life", "hud.life"),
        )

    @staticmethod
    def _draw_hud(
        screen: Any,
        pygame_module: Any,
        text_font: Any,
        asset_catalog: AssetCatalog | None,
        score: int,
        high_score: int,
        level: int,
        lives: int,
        life_key: str,
    ) -> None:
        x_cursor = 16
        y_cursor = 14
        for _ in range(max(lives, 0)):
            if RenderSystem._draw_sprite_or_fallback(
                screen=screen,
                pygame_module=pygame_module,
                asset_catalog=asset_catalog,
                sprite_key=life_key,
                x=x_cursor,
                y=y_cursor,
                width=20,
                height=16,
                fallback_color=(160, 245, 160),
                draw_fallback_rect=False,
            ):
                x_cursor += 24
                continue

            lives_text = text_font.render(f"Lives: {lives}", True, (245, 245, 245))
            screen.blit(lives_text, (16, y_cursor))
            break

        score_origin_x = 16
        score_origin_y = 38
        if not RenderSystem._draw_numeric_hud(
            screen=screen,
            pygame_module=pygame_module,
            asset_catalog=asset_catalog,
            prefix="Score",
            value=score,
            x=score_origin_x,
            y=score_origin_y,
            text_font=text_font,
        ):
            fallback_hud = text_font.render(
                f"Score: {score}   High Score: {high_score}   Level: {level}",
                True,
                (245, 245, 245),
            )
            screen.blit(fallback_hud, (score_origin_x, score_origin_y))
            return

        hud = text_font.render(
            f"High Score: {high_score}   Level: {level}",
            True,
            (245, 245, 245),
        )
        screen.blit(hud, (16, 58))

    @staticmethod
    def _draw_numeric_hud(
        screen: Any,
        pygame_module: Any,
        asset_catalog: AssetCatalog | None,
        prefix: str,
        value: int,
        x: int,
        y: int,
        text_font: Any,
    ) -> bool:
        label_surface = text_font.render(f"{prefix}:", True, (245, 245, 245))
        screen.blit(label_surface, (x, y))
        cursor_x = x + label_surface.get_width() + 8

        rendered_any = False
        for digit in str(max(0, value)):
            sprite_key = f"hud.numeral.{digit}"
            rendered = RenderSystem._draw_sprite_or_fallback(
                screen=screen,
                pygame_module=pygame_module,
                asset_catalog=asset_catalog,
                sprite_key=sprite_key,
                x=cursor_x,
                y=y,
                width=14,
                height=18,
                fallback_color=(240, 240, 240),
                draw_fallback_rect=False,
            )
            if not rendered:
                return False
            cursor_x += 16
            rendered_any = True
        return rendered_any

    @staticmethod
    def _draw_sprite_or_fallback(
        screen: Any,
        pygame_module: Any,
        asset_catalog: AssetCatalog | None,
        sprite_key: str,
        x: float,
        y: float,
        width: int,
        height: int,
        fallback_color: tuple[int, int, int],
        draw_fallback_rect: bool = True,
    ) -> bool:
        if asset_catalog is not None:
            sprite = asset_catalog.get_surface(
                key=sprite_key,
                pygame_module=pygame_module,
                size=(width, height),
            )
            if sprite is not None:
                screen.blit(sprite, (x, y))
                return True

        if draw_fallback_rect:
            pygame_module.draw.rect(
                screen,
                fallback_color,
                pygame_module.Rect(x, y, width, height),
            )
        return False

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
