from dataclasses import dataclass
from typing import Any

from src.core.config import GameConfig
from src.entities.player import Player
from src.systems.render_system import RenderSystem


@dataclass
class FakeSurface:
    label: str
    width: int = 24
    height: int = 16

    def get_width(self) -> int:
        return self.width

    def get_height(self) -> int:
        return self.height


class FakeFont:
    def render(self, text: str, _antialias: bool, _color: tuple[int, int, int]) -> FakeSurface:
        return FakeSurface(label=text, width=max(8, len(text) * 7), height=18)


class FakeScreen:
    def __init__(self) -> None:
        self.fills: list[tuple[int, int, int]] = []
        self.blits: list[tuple[str, tuple[float, float]]] = []

    def fill(self, color: tuple[int, int, int]) -> None:
        self.fills.append(color)

    def blit(self, surface: FakeSurface, position: tuple[float, float]) -> None:
        self.blits.append((surface.label, position))

    def get_width(self) -> int:
        return 800


class _Draw:
    def __init__(self) -> None:
        self.rect_calls: list[tuple[tuple[int, int, int], tuple[float, float, int, int]]] = []

    def rect(
        self,
        _screen: FakeScreen,
        color: tuple[int, int, int],
        rect: tuple[float, float, int, int],
    ) -> None:
        self.rect_calls.append((color, rect))


class FakePygame:
    def __init__(self) -> None:
        self.draw = _Draw()

    @staticmethod
    def Rect(x: float, y: float, width: int, height: int) -> tuple[float, float, int, int]:
        return (x, y, width, height)


class FakeCatalog:
    def __init__(self, available_keys: set[str]) -> None:
        self.available_keys = available_keys

    def get_surface(
        self,
        key: str,
        pygame_module: Any,  # noqa: ARG002 - Interface compatibility.
        size: tuple[int, int] | None = None,
    ) -> FakeSurface | None:
        if key not in self.available_keys:
            return None
        width, height = size or (24, 16)
        return FakeSurface(label=key, width=width, height=height)


def test_hud_renders_lives_and_score_digits_with_assets() -> None:
    screen = FakeScreen()
    pygame_module = FakePygame()
    font = FakeFont()
    config = GameConfig()
    render_system = RenderSystem()
    player = Player(x=120, y=500, lives=2)
    catalog = FakeCatalog(
        available_keys={
            "player.default",
            "hud.life",
            "hud.numeral.0",
            "hud.numeral.1",
            "hud.numeral.2",
            "hud.numeral.3",
            "hud.numeral.4",
            "hud.numeral.5",
            "hud.numeral.6",
            "hud.numeral.7",
            "hud.numeral.8",
            "hud.numeral.9",
        }
    )

    render_system.render_gameplay(
        screen=screen,
        pygame_module=pygame_module,
        text_font=font,
        config=config,
        player=player,
        enemies=[],
        projectiles=[],
        score=12,
        high_score=90,
        level=1,
        asset_catalog=catalog,
        sprite_keys={"player": "player.default", "hud_life": "hud.life"},
    )

    blitted_labels = [label for (label, _) in screen.blits]
    assert blitted_labels.count("hud.life") == 2
    assert "hud.numeral.1" in blitted_labels
    assert "hud.numeral.2" in blitted_labels

    screen.blits.clear()
    player.lives = 1
    render_system.render_gameplay(
        screen=screen,
        pygame_module=pygame_module,
        text_font=font,
        config=config,
        player=player,
        enemies=[],
        projectiles=[],
        score=349,
        high_score=90,
        level=2,
        asset_catalog=catalog,
        sprite_keys={"player": "player.default", "hud_life": "hud.life"},
    )
    updated_labels = [label for (label, _) in screen.blits]
    assert updated_labels.count("hud.life") == 1
    assert "hud.numeral.3" in updated_labels
    assert "hud.numeral.4" in updated_labels
    assert "hud.numeral.9" in updated_labels


def test_hud_falls_back_to_text_when_assets_are_missing() -> None:
    screen = FakeScreen()
    pygame_module = FakePygame()
    font = FakeFont()
    config = GameConfig()
    render_system = RenderSystem()
    player = Player(x=120, y=500, lives=3)
    catalog = FakeCatalog(available_keys={"player.default"})

    render_system.render_gameplay(
        screen=screen,
        pygame_module=pygame_module,
        text_font=font,
        config=config,
        player=player,
        enemies=[],
        projectiles=[],
        score=7,
        high_score=20,
        level=1,
        asset_catalog=catalog,
        sprite_keys={"player": "player.default", "hud_life": "hud.life"},
    )

    labels = [label for (label, _) in screen.blits]
    assert any(label.startswith("Lives: 3") for label in labels)
    assert any("Score: 7" in label for label in labels)
