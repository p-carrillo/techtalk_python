from pathlib import Path

from src.assets.asset_catalog import AssetCatalog


def test_catalog_resolves_known_key_to_deterministic_path(tmp_path: Path) -> None:
    catalog = AssetCatalog(asset_root=tmp_path)

    resolved = catalog.resolve_path("player.default")

    assert resolved == tmp_path / "playerShip1_green.png"


def test_catalog_returns_placeholder_for_missing_key() -> None:
    catalog = AssetCatalog(asset_root=Path("."))

    descriptor = catalog.get_descriptor("unknown.key")

    assert descriptor.relative_path is None
    assert catalog.consume_warnings() == ["Missing asset key: unknown.key"]


def test_catalog_caches_loaded_surface(tmp_path: Path) -> None:
    image_path = tmp_path / "playerShip1_green.png"
    image_path.write_text("dummy")
    catalog = AssetCatalog(asset_root=tmp_path)
    call_count = 0

    def loader(_path: Path) -> object:
        nonlocal call_count
        call_count += 1
        return object()

    first = catalog.load_surface("player.default", loader=loader)
    second = catalog.load_surface("player.default", loader=loader)

    assert call_count == 1
    assert first is second


def test_catalog_returns_none_for_missing_files_and_warns(tmp_path: Path) -> None:
    catalog = AssetCatalog(asset_root=tmp_path)

    surface = catalog.load_surface("player.default", loader=lambda _path: object())

    assert surface is None
    warnings = catalog.consume_warnings()
    assert len(warnings) == 1
    assert "Missing asset file:" in warnings[0]
