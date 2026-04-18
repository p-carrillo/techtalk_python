from src.entities.enemy import Enemy
from src.entities.player import Player
from src.systems.input_system import InputState
from src.systems.movement_system import MovementSystem


def test_move_player_clamps_to_left_boundary() -> None:
    player = Player(x=5, y=20, speed=200)
    input_state = InputState(move_left=True)

    MovementSystem.move_player(player, input_state, delta_seconds=0.2, world_width=800)

    assert player.x == 0.0


def test_enemy_formation_reverses_direction_on_border_hit() -> None:
    enemy = Enemy(x=95, y=40, width=10, height=8, speed=60)

    direction = MovementSystem.update_enemy_formation(
        enemies=[enemy],
        delta_seconds=0.2,
        direction=1,
        world_width=100,
        descent_step=10,
    )

    assert direction == -1
    assert enemy.x == 90.0
    assert enemy.y == 50

