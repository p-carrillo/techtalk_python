"""Movement system."""

from src.entities.enemy import Enemy
from src.entities.player import Player
from src.entities.projectile import Projectile
from src.systems.input_system import InputState


class MovementSystem:
    """Update position of moving entities."""

    @staticmethod
    def move_player(
        player: Player,
        input_state: InputState,
        delta_seconds: float,
        world_width: int,
    ) -> None:
        horizontal = 0
        if input_state.move_left and not input_state.move_right:
            horizontal = -1
        elif input_state.move_right and not input_state.move_left:
            horizontal = 1

        player.x += horizontal * player.speed * delta_seconds
        player.x = max(0.0, min(player.x, world_width - player.width))

    @staticmethod
    def update_projectiles(
        projectiles: list[Projectile],
        delta_seconds: float,
        world_height: int,
    ) -> list[Projectile]:
        for projectile in projectiles:
            if not projectile.active:
                continue
            projectile.update(delta_seconds)
            if projectile.bottom < 0 or projectile.top > world_height:
                projectile.active = False
        return [projectile for projectile in projectiles if projectile.active]

    @staticmethod
    def update_enemy_formation(
        enemies: list[Enemy],
        delta_seconds: float,
        direction: int,
        world_width: int,
        descent_step: float = 18.0,
    ) -> int:
        living_enemies = [enemy for enemy in enemies if enemy.alive]
        if not living_enemies:
            return direction

        for enemy in living_enemies:
            enemy.x += direction * enemy.speed * delta_seconds

        hit_edge = any(
            enemy.left <= 0 or enemy.right >= world_width for enemy in living_enemies
        )
        if hit_edge:
            direction *= -1
            for enemy in living_enemies:
                enemy.x = max(0.0, min(enemy.x, world_width - enemy.width))
                enemy.y += descent_step

        return direction

