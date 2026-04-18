"""Collision system."""

from dataclasses import dataclass

from src.entities.enemy import Enemy
from src.entities.player import Player
from src.entities.projectile import Projectile


@dataclass(frozen=True)
class CollisionResult:
    """Results of collision checks in a frame."""

    enemy_hits: int
    player_hits: int


def _intersects(a: object, b: object) -> bool:
    return (
        getattr(a, "left") < getattr(b, "right")
        and getattr(a, "right") > getattr(b, "left")
        and getattr(a, "top") < getattr(b, "bottom")
        and getattr(a, "bottom") > getattr(b, "top")
    )


class CollisionSystem:
    """Resolve projectile collisions."""

    @staticmethod
    def resolve(
        projectiles: list[Projectile],
        enemies: list[Enemy],
        player: Player,
    ) -> CollisionResult:
        enemy_hits = 0
        player_hits = 0

        for projectile in projectiles:
            if not projectile.active:
                continue

            if projectile.owner == "player":
                for enemy in enemies:
                    if enemy.alive and _intersects(projectile, enemy):
                        enemy.alive = False
                        projectile.active = False
                        enemy_hits += 1
                        break
            elif _intersects(projectile, player):
                projectile.active = False
                player.take_hit()
                player_hits += 1

        return CollisionResult(enemy_hits=enemy_hits, player_hits=player_hits)

    @staticmethod
    def enemies_reached_player(enemies: list[Enemy], player: Player) -> bool:
        return any(enemy.alive and enemy.bottom >= player.top for enemy in enemies)

