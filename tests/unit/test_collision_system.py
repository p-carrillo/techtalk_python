from src.entities.enemy import Enemy
from src.entities.player import Player
from src.entities.projectile import Projectile
from src.systems.collision_system import CollisionSystem


def test_player_projectile_hits_enemy() -> None:
    player = Player(x=0, y=0)
    enemy = Enemy(x=50, y=50)
    projectile = Projectile(x=55, y=52, velocity_y=-10, owner="player")

    result = CollisionSystem.resolve([projectile], [enemy], player)

    assert result.enemy_hits == 1
    assert result.player_hits == 0
    assert enemy.alive is False
    assert projectile.active is False


def test_enemy_projectile_hits_player() -> None:
    player = Player(x=40, y=40, lives=2)
    projectile = Projectile(x=45, y=45, velocity_y=20, owner="enemy")

    result = CollisionSystem.resolve([projectile], [], player)

    assert result.enemy_hits == 0
    assert result.player_hits == 1
    assert player.lives == 1
    assert projectile.active is False

