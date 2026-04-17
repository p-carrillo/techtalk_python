#!/usr/bin/env python3
"""Space Invaders en pygame, sin assets externos."""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

import pygame


WIDTH = 960
HEIGHT = 720
FPS = 60

PLAYER_WIDTH = 64
PLAYER_HEIGHT = 30
PLAYER_SPEED = 420
PLAYER_SHOT_COOLDOWN = 0.22

BULLET_WIDTH = 5
BULLET_HEIGHT = 16
PLAYER_BULLET_SPEED = -560
ENEMY_BULLET_SPEED = 300

ENEMY_ROWS = 5
ENEMY_COLS = 10
ENEMY_WIDTH = 46
ENEMY_HEIGHT = 32

MARGIN_X = 32
MARGIN_TOP = 92

SCORE_BY_ROW = {0: 40, 1: 30, 2: 20, 3: 10, 4: 10}

BACKGROUND = (8, 12, 28)
HUD_COLOR = (220, 232, 255)


@dataclass
class Bullet:
    rect: pygame.Rect
    speed: float
    owner: str  # "player" o "enemy"


@dataclass
class Enemy:
    base_x: float
    base_y: float
    row: int
    col: int
    alive: bool = True


@dataclass
class Brick:
    rect: pygame.Rect
    health: int = 2


class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Space Invaders")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("consolas", 56, bold=True)
        self.big_font = pygame.font.SysFont("consolas", 34, bold=True)
        self.ui_font = pygame.font.SysFont("consolas", 24)
        self.small_font = pygame.font.SysFont("consolas", 20)

        self.running = True
        self.state = "start"  # start | playing | game_over

        self.highscore_path = Path(__file__).with_name(".space_invaders_highscore")
        self.highscore = self._load_highscore()

        self.stars = self._build_starfield(95)
        self.reset_game()

    def _load_highscore(self) -> int:
        try:
            raw = self.highscore_path.read_text(encoding="utf-8").strip()
            return max(0, int(raw))
        except (FileNotFoundError, ValueError, OSError):
            return 0

    def _save_highscore(self) -> None:
        try:
            self.highscore_path.write_text(str(self.highscore), encoding="utf-8")
        except OSError:
            pass

    def _build_starfield(self, amount: int) -> list[dict[str, float]]:
        stars: list[dict[str, float]] = []
        for _ in range(amount):
            stars.append(
                {
                    "x": random.uniform(0, WIDTH),
                    "y": random.uniform(0, HEIGHT),
                    "r": random.choice([1, 1, 2]),
                    "v": random.uniform(10, 42),
                }
            )
        return stars

    def reset_game(self) -> None:
        self.score = 0
        self.level = 1
        self.lives = 3
        self.player = pygame.Rect(
            WIDTH // 2 - PLAYER_WIDTH // 2,
            HEIGHT - 86,
            PLAYER_WIDTH,
            PLAYER_HEIGHT,
        )
        self.player_shot_timer = 0.0
        self.player_respawn_timer = 0.0

        self.player_bullets: list[Bullet] = []
        self.enemy_bullets: list[Bullet] = []

        self.start_level()

    def start_level(self) -> None:
        self.player.centerx = WIDTH // 2
        self.player.bottom = HEIGHT - 38
        self.player_shot_timer = 0.0
        self.player_respawn_timer = 0.8

        start_x = 120
        start_y = MARGIN_TOP
        spacing_x = 72
        spacing_y = 56

        self.enemies: list[Enemy] = []
        for row in range(ENEMY_ROWS):
            for col in range(ENEMY_COLS):
                self.enemies.append(
                    Enemy(
                        base_x=start_x + col * spacing_x,
                        base_y=start_y + row * spacing_y,
                        row=row,
                        col=col,
                    )
                )

        self.enemy_offset_x = 0.0
        self.enemy_offset_y = 0.0
        self.enemy_dir = 1
        self.enemy_speed = 62 + (self.level - 1) * 10
        self.enemy_drop = 28
        self.enemy_shot_timer = 0.0
        self.enemy_shot_interval = max(0.34, 1.08 - (self.level - 1) * 0.075)

        self.player_bullets.clear()
        self.enemy_bullets.clear()
        self.bunkers = self._create_bunkers()

    def _create_bunkers(self) -> list[Brick]:
        pattern = [
            "  xxxx  xxxx  ",
            " xxxxxxxxxxxx ",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxx  xxxxxx",
            "xxxxx    xxxxx",
        ]
        cell = 8
        bunker_count = 4
        bunker_gap = 70
        bunker_width = len(pattern[0]) * cell
        total_width = bunker_count * bunker_width + (bunker_count - 1) * bunker_gap
        start_x = (WIDTH - total_width) // 2
        top_y = HEIGHT - 196

        bricks: list[Brick] = []
        for bunker_index in range(bunker_count):
            bx = start_x + bunker_index * (bunker_width + bunker_gap)
            for row, line in enumerate(pattern):
                for col, ch in enumerate(line):
                    if ch == "x":
                        bricks.append(
                            Brick(
                                rect=pygame.Rect(bx + col * cell, top_y + row * cell, cell, cell),
                                health=2,
                            )
                        )
        return bricks

    def _enemy_rect(self, enemy: Enemy) -> pygame.Rect:
        return pygame.Rect(
            int(enemy.base_x + self.enemy_offset_x),
            int(enemy.base_y + self.enemy_offset_y),
            ENEMY_WIDTH,
            ENEMY_HEIGHT,
        )

    def _alive_enemies(self) -> list[Enemy]:
        return [enemy for enemy in self.enemies if enemy.alive]

    def run(self) -> None:
        while self.running:
            dt = min(0.05, self.clock.tick(FPS) / 1000.0)
            self._handle_events()
            self._update(dt)
            self._draw()

        self._save_highscore()
        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if self.state == "start":
                        self.state = "playing"
                        self.player_respawn_timer = 0.0
                    elif self.state == "game_over":
                        self.state = "playing"
                        self.reset_game()

    def _update(self, dt: float) -> None:
        self._update_stars(dt)
        if self.state != "playing":
            return

        keys = pygame.key.get_pressed()
        if self.player_respawn_timer <= 0:
            movement = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                movement -= 1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                movement += 1

            self.player.x += int(movement * PLAYER_SPEED * dt)
            self.player.x = max(MARGIN_X, min(WIDTH - MARGIN_X - PLAYER_WIDTH, self.player.x))

            if keys[pygame.K_SPACE]:
                self._fire_player_bullet()

        if self.player_shot_timer > 0:
            self.player_shot_timer -= dt
        if self.player_respawn_timer > 0:
            self.player_respawn_timer -= dt

        self._update_enemy_formation(dt)
        self._update_enemy_shooting(dt)
        self._update_bullets(dt)
        self._resolve_collisions()
        self._check_state()

    def _update_stars(self, dt: float) -> None:
        for star in self.stars:
            star["y"] += star["v"] * dt
            if star["y"] > HEIGHT:
                star["y"] = -2
                star["x"] = random.uniform(0, WIDTH)

    def _update_enemy_formation(self, dt: float) -> None:
        alive = self._alive_enemies()
        if not alive:
            return

        step_x = self.enemy_dir * self.enemy_speed * dt

        will_hit_edge = False
        for enemy in alive:
            projected_left = enemy.base_x + self.enemy_offset_x + step_x
            projected_right = projected_left + ENEMY_WIDTH
            if projected_left < MARGIN_X or projected_right > WIDTH - MARGIN_X:
                will_hit_edge = True
                break

        if will_hit_edge:
            self.enemy_dir *= -1
            self.enemy_offset_y += self.enemy_drop
            self.enemy_speed = min(240, self.enemy_speed + 3)
        else:
            self.enemy_offset_x += step_x

    def _update_enemy_shooting(self, dt: float) -> None:
        alive = self._alive_enemies()
        if not alive:
            return

        self.enemy_shot_timer += dt
        if self.enemy_shot_timer < self.enemy_shot_interval:
            return

        self.enemy_shot_timer = 0.0

        bottom_per_column: dict[int, Enemy] = {}
        for enemy in alive:
            current = bottom_per_column.get(enemy.col)
            if current is None or enemy.row > current.row:
                bottom_per_column[enemy.col] = enemy

        if not bottom_per_column:
            return

        shooter = random.choice(list(bottom_per_column.values()))
        shooter_rect = self._enemy_rect(shooter)
        bullet_rect = pygame.Rect(0, 0, BULLET_WIDTH, BULLET_HEIGHT)
        bullet_rect.midtop = (shooter_rect.centerx, shooter_rect.bottom + 4)
        self.enemy_bullets.append(Bullet(rect=bullet_rect, speed=ENEMY_BULLET_SPEED, owner="enemy"))

        self.enemy_shot_interval = max(0.22, self.enemy_shot_interval - 0.0025)

    def _fire_player_bullet(self) -> None:
        if self.player_shot_timer > 0:
            return
        if len(self.player_bullets) >= 3:
            return

        self.player_shot_timer = PLAYER_SHOT_COOLDOWN
        bullet_rect = pygame.Rect(0, 0, BULLET_WIDTH, BULLET_HEIGHT)
        bullet_rect.midbottom = (self.player.centerx, self.player.top - 2)
        self.player_bullets.append(Bullet(rect=bullet_rect, speed=PLAYER_BULLET_SPEED, owner="player"))

    def _update_bullets(self, dt: float) -> None:
        for bullet in self.player_bullets:
            bullet.rect.y += int(bullet.speed * dt)
        for bullet in self.enemy_bullets:
            bullet.rect.y += int(bullet.speed * dt)

        self.player_bullets = [b for b in self.player_bullets if b.rect.bottom > -30]
        self.enemy_bullets = [b for b in self.enemy_bullets if b.rect.top < HEIGHT + 30]

    def _resolve_collisions(self) -> None:
        self._bullet_vs_bunkers(self.player_bullets)
        self._bullet_vs_bunkers(self.enemy_bullets)
        self._bullet_vs_bullet()
        self._player_bullets_vs_enemies()
        self._enemy_bullets_vs_player()

    def _bullet_vs_bunkers(self, bullets: list[Bullet]) -> None:
        survivors: list[Bullet] = []
        for bullet in bullets:
            hit = False
            for brick in self.bunkers:
                if bullet.rect.colliderect(brick.rect):
                    brick.health -= 1
                    hit = True
                    break
            if not hit:
                survivors.append(bullet)

        self.bunkers = [brick for brick in self.bunkers if brick.health > 0]

        if bullets is self.player_bullets:
            self.player_bullets = survivors
        else:
            self.enemy_bullets = survivors

    def _bullet_vs_bullet(self) -> None:
        player_survivors: list[Bullet] = []
        enemy_to_remove: set[int] = set()

        for p_bullet in self.player_bullets:
            collided = False
            for idx, e_bullet in enumerate(self.enemy_bullets):
                if idx in enemy_to_remove:
                    continue
                if p_bullet.rect.colliderect(e_bullet.rect):
                    enemy_to_remove.add(idx)
                    collided = True
                    break
            if not collided:
                player_survivors.append(p_bullet)

        self.player_bullets = player_survivors
        self.enemy_bullets = [b for idx, b in enumerate(self.enemy_bullets) if idx not in enemy_to_remove]

    def _player_bullets_vs_enemies(self) -> None:
        remaining_bullets: list[Bullet] = []

        for bullet in self.player_bullets:
            hit_enemy = False
            for enemy in self.enemies:
                if not enemy.alive:
                    continue
                enemy_rect = self._enemy_rect(enemy)
                if bullet.rect.colliderect(enemy_rect):
                    enemy.alive = False
                    hit_enemy = True
                    self.score += SCORE_BY_ROW.get(enemy.row, 10)
                    if self.score > self.highscore:
                        self.highscore = self.score
                    break

            if not hit_enemy:
                remaining_bullets.append(bullet)

        self.player_bullets = remaining_bullets

    def _enemy_bullets_vs_player(self) -> None:
        if self.player_respawn_timer > 0:
            return

        remaining_bullets: list[Bullet] = []
        took_hit = False

        for bullet in self.enemy_bullets:
            if bullet.rect.colliderect(self.player):
                took_hit = True
            else:
                remaining_bullets.append(bullet)

        self.enemy_bullets = remaining_bullets

        if took_hit:
            self.lives -= 1
            self.player_respawn_timer = 1.2
            self.player.centerx = WIDTH // 2
            self.player_bullets.clear()
            self.enemy_bullets.clear()

    def _check_state(self) -> None:
        alive = self._alive_enemies()

        if not alive:
            self.score += 140 + self.level * 10
            if self.score > self.highscore:
                self.highscore = self.score
            self.level += 1
            self.start_level()
            return

        lowest_enemy = max(self._enemy_rect(enemy).bottom for enemy in alive)
        if lowest_enemy >= self.player.top:
            self.lives = 0

        if self.lives <= 0:
            self.state = "game_over"
            self._save_highscore()

    def _draw(self) -> None:
        self.screen.fill(BACKGROUND)
        self._draw_stars()

        if self.state == "playing":
            self._draw_playfield()
        elif self.state == "start":
            self._draw_playfield(dimmed=True)
            self._draw_start_overlay()
        elif self.state == "game_over":
            self._draw_playfield(dimmed=True)
            self._draw_game_over_overlay()

        self._draw_hud()
        pygame.display.flip()

    def _draw_stars(self) -> None:
        for star in self.stars:
            color = (130, 140, 170) if star["r"] == 1 else (190, 200, 235)
            pygame.draw.circle(self.screen, color, (int(star["x"]), int(star["y"])), int(star["r"]))

    def _draw_playfield(self, dimmed: bool = False) -> None:
        for brick in self.bunkers:
            color = (72, 196, 104) if brick.health == 2 else (132, 224, 154)
            pygame.draw.rect(self.screen, color, brick.rect)

        for enemy in self.enemies:
            if not enemy.alive:
                continue
            self._draw_enemy(enemy)

        for bullet in self.player_bullets:
            pygame.draw.rect(self.screen, (255, 242, 120), bullet.rect)
        for bullet in self.enemy_bullets:
            pygame.draw.rect(self.screen, (255, 110, 94), bullet.rect)

        blink_off = self.player_respawn_timer > 0 and int(self.player_respawn_timer * 10) % 2 == 0
        if not blink_off or self.state != "playing":
            self._draw_player()

        if dimmed:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 120))
            self.screen.blit(overlay, (0, 0))

    def _draw_player(self) -> None:
        ship = self.player
        hull_color = (118, 227, 255)
        accent = (217, 249, 255)

        pygame.draw.rect(self.screen, hull_color, ship)
        cockpit = pygame.Rect(ship.centerx - 11, ship.y - 8, 22, 8)
        pygame.draw.rect(self.screen, accent, cockpit)
        pygame.draw.rect(self.screen, (88, 190, 226), pygame.Rect(ship.x + 5, ship.bottom - 7, ship.width - 10, 5))

    def _draw_enemy(self, enemy: Enemy) -> None:
        palette = [
            (255, 108, 108),
            (255, 170, 74),
            (255, 234, 102),
            (145, 244, 135),
            (124, 197, 255),
        ]
        body = self._enemy_rect(enemy)
        color = palette[enemy.row % len(palette)]

        pygame.draw.rect(self.screen, color, body, border_radius=4)
        eye_y = body.y + 9
        pygame.draw.rect(self.screen, (22, 28, 44), pygame.Rect(body.x + 10, eye_y, 6, 5))
        pygame.draw.rect(self.screen, (22, 28, 44), pygame.Rect(body.right - 16, eye_y, 6, 5))
        pygame.draw.rect(self.screen, (22, 28, 44), pygame.Rect(body.x + 8, body.bottom - 8, body.width - 16, 4))

    def _draw_hud(self) -> None:
        score_text = self.ui_font.render(f"SCORE  {self.score}", True, HUD_COLOR)
        high_text = self.ui_font.render(f"HIGH  {self.highscore}", True, HUD_COLOR)
        level_text = self.ui_font.render(f"LEVEL  {self.level}", True, HUD_COLOR)
        lives_text = self.ui_font.render(f"LIVES  {self.lives}", True, HUD_COLOR)

        self.screen.blit(score_text, (20, 14))
        self.screen.blit(high_text, (280, 14))
        self.screen.blit(level_text, (540, 14))
        self.screen.blit(lives_text, (760, 14))

        pygame.draw.line(self.screen, (80, 94, 128), (0, 50), (WIDTH, 50), 2)

    def _draw_start_overlay(self) -> None:
        title = self.title_font.render("SPACE INVADERS", True, (246, 250, 255))
        prompt = self.big_font.render("Pulsa ENTER o ESPACIO para empezar", True, (180, 226, 255))
        controls = self.small_font.render("Mover: A/D o flechas  |  Disparo: ESPACIO  |  Salir: ESC", True, (178, 188, 210))

        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 70)))
        self.screen.blit(prompt, prompt.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5)))
        self.screen.blit(controls, controls.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))

    def _draw_game_over_overlay(self) -> None:
        title = self.title_font.render("GAME OVER", True, (255, 124, 124))
        score_line = self.big_font.render(f"Puntuacion final: {self.score}", True, (240, 243, 255))
        retry = self.big_font.render("Pulsa ENTER o ESPACIO para reiniciar", True, (180, 226, 255))

        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 70)))
        self.screen.blit(score_line, score_line.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 5)))
        self.screen.blit(retry, retry.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 45)))


def main() -> None:
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
