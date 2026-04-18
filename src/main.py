"""CLI entrypoint."""

from src.core.game import SpaceInvadersGame


def main() -> None:
    """Run game process."""
    game = SpaceInvadersGame()
    game.run()


if __name__ == "__main__":
    main()

