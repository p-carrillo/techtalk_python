"""Semantic catalog and lazy loader for runtime assets."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class AssetDescriptor:
    """Asset descriptor for a semantic key."""

    key: str
    relative_path: Path | None
    fallback_color: tuple[int, int, int]


class AssetCatalog:
    """Catalog of semantic asset keys with cached loading."""

    _DESCRIPTORS: dict[str, AssetDescriptor] = {
        "player.default": AssetDescriptor(
            key="player.default",
            relative_path=Path("playerShip1_green.png"),
            fallback_color=(40, 225, 120),
        ),
        "enemy.basic.red": AssetDescriptor(
            key="enemy.basic.red",
            relative_path=Path("Enemies/enemyRed1.png"),
            fallback_color=(225, 80, 90),
        ),
        "laser.player": AssetDescriptor(
            key="laser.player",
            relative_path=Path("Lasers/laserBlue02.png"),
            fallback_color=(245, 245, 245),
        ),
        "laser.enemy": AssetDescriptor(
            key="laser.enemy",
            relative_path=Path("Lasers/laserRed02.png"),
            fallback_color=(245, 190, 70),
        ),
        "hud.life": AssetDescriptor(
            key="hud.life",
            relative_path=Path("UI/playerLife1_green.png"),
            fallback_color=(180, 255, 180),
        ),
        "hud.numeral.0": AssetDescriptor(
            key="hud.numeral.0",
            relative_path=Path("UI/numeral0.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.1": AssetDescriptor(
            key="hud.numeral.1",
            relative_path=Path("UI/numeral1.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.2": AssetDescriptor(
            key="hud.numeral.2",
            relative_path=Path("UI/numeral2.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.3": AssetDescriptor(
            key="hud.numeral.3",
            relative_path=Path("UI/numeral3.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.4": AssetDescriptor(
            key="hud.numeral.4",
            relative_path=Path("UI/numeral4.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.5": AssetDescriptor(
            key="hud.numeral.5",
            relative_path=Path("UI/numeral5.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.6": AssetDescriptor(
            key="hud.numeral.6",
            relative_path=Path("UI/numeral6.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.7": AssetDescriptor(
            key="hud.numeral.7",
            relative_path=Path("UI/numeral7.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.8": AssetDescriptor(
            key="hud.numeral.8",
            relative_path=Path("UI/numeral8.png"),
            fallback_color=(245, 245, 245),
        ),
        "hud.numeral.9": AssetDescriptor(
            key="hud.numeral.9",
            relative_path=Path("UI/numeral9.png"),
            fallback_color=(245, 245, 245),
        ),
    }

    def __init__(self, asset_root: Path | None) -> None:
        self.asset_root = asset_root
        self._cache: dict[tuple[str, tuple[int, int] | None], Any] = {}
        self._warnings: list[str] = []
        self._warning_set: set[str] = set()

    def get_descriptor(self, key: str) -> AssetDescriptor:
        """Return descriptor for a semantic key."""
        descriptor = self._DESCRIPTORS.get(key)
        if descriptor is not None:
            return descriptor
        warning = f"Missing asset key: {key}"
        self._warn_once(warning)
        return AssetDescriptor(
            key=key,
            relative_path=None,
            fallback_color=(180, 180, 180),
        )

    def resolve_path(self, key: str) -> Path | None:
        """Resolve full file path for a key if possible."""
        descriptor = self.get_descriptor(key)
        if self.asset_root is None or descriptor.relative_path is None:
            return None
        return self.asset_root / descriptor.relative_path

    def load_surface(
        self,
        key: str,
        loader: Callable[[Path], Any],
        size: tuple[int, int] | None = None,
        scaler: Callable[[Any, tuple[int, int]], Any] | None = None,
    ) -> Any | None:
        """Load and cache a surface by semantic key."""
        cache_key = (key, size)
        if cache_key in self._cache:
            return self._cache[cache_key]

        path = self.resolve_path(key)
        if path is None:
            self._cache[cache_key] = None
            return None

        if not path.exists():
            self._warn_once(f"Missing asset file: {path}")
            self._cache[cache_key] = None
            return None

        try:
            surface = loader(path)
        except Exception as exc:  # pragma: no cover - defensive runtime guard.
            self._warn_once(f"Failed to load asset '{key}' from {path}: {exc}")
            self._cache[cache_key] = None
            return None

        if size is not None and scaler is not None:
            try:
                surface = scaler(surface, size)
            except Exception as exc:  # pragma: no cover - defensive runtime guard.
                self._warn_once(f"Failed to scale asset '{key}' to {size}: {exc}")

        self._cache[cache_key] = surface
        return surface

    def get_surface(
        self,
        key: str,
        pygame_module: Any,
        size: tuple[int, int] | None = None,
    ) -> Any | None:
        """Load a surface using pygame helpers."""

        def _loader(path: Path) -> Any:
            loaded = pygame_module.image.load(str(path))
            if hasattr(loaded, "convert_alpha"):
                try:
                    return loaded.convert_alpha()
                except Exception:
                    return loaded
            return loaded

        def _scaler(surface: Any, target_size: tuple[int, int]) -> Any:
            if hasattr(pygame_module.transform, "smoothscale"):
                return pygame_module.transform.smoothscale(surface, target_size)
            return pygame_module.transform.scale(surface, target_size)

        return self.load_surface(
            key=key,
            loader=_loader,
            size=size,
            scaler=_scaler if size is not None else None,
        )

    def consume_warnings(self) -> list[str]:
        """Return and clear current warnings."""
        warnings = list(self._warnings)
        self._warnings.clear()
        return warnings

    def _warn_once(self, message: str) -> None:
        if message in self._warning_set:
            return
        self._warning_set.add(message)
        self._warnings.append(message)
