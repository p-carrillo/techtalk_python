from pathlib import Path

from src.core.asset_runtime import resolve_asset_runtime
from src.core.config import GameConfig


def test_config_has_asset_candidates_in_expected_order() -> None:
    config = GameConfig()

    assert config.asset_root_candidates == (Path(".ia/assets"), Path(".ai/assets"))


def test_resolver_prefers_alias_directory_when_both_exist(tmp_path: Path) -> None:
    (tmp_path / ".ia/assets").mkdir(parents=True)
    (tmp_path / ".ai/assets").mkdir(parents=True)

    runtime = resolve_asset_runtime(
        candidates=(Path(".ia/assets"), Path(".ai/assets")),
        base_dir=tmp_path,
    )

    assert runtime.asset_root == tmp_path / ".ia/assets"
    assert runtime.placeholder_mode is False
    assert runtime.warnings == ()


def test_resolver_uses_fallback_directory_when_primary_missing(tmp_path: Path) -> None:
    (tmp_path / ".ai/assets").mkdir(parents=True)

    runtime = resolve_asset_runtime(
        candidates=(Path(".ia/assets"), Path(".ai/assets")),
        base_dir=tmp_path,
    )

    assert runtime.asset_root == tmp_path / ".ai/assets"
    assert runtime.placeholder_mode is False
    assert runtime.warnings == ()


def test_resolver_enables_placeholder_mode_when_no_directories_exist(
    tmp_path: Path,
) -> None:
    runtime = resolve_asset_runtime(
        candidates=(Path(".ia/assets"), Path(".ai/assets")),
        base_dir=tmp_path,
    )

    assert runtime.asset_root is None
    assert runtime.placeholder_mode is True
    assert runtime.warnings
