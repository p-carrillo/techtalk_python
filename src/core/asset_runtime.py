"""Asset runtime resolution helpers."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable


@dataclass(frozen=True)
class AssetRuntime:
    """Resolved asset root and fallback mode information."""

    asset_root: Path | None
    placeholder_mode: bool
    warnings: tuple[str, ...]


def resolve_asset_runtime(
    candidates: tuple[Path, ...],
    base_dir: Path | None = None,
    exists_fn: Callable[[Path], bool] | None = None,
) -> AssetRuntime:
    """Resolve an asset root from configured candidates."""
    root_dir = base_dir or Path.cwd()
    path_exists = exists_fn or Path.exists

    for candidate in candidates:
        resolved = candidate if candidate.is_absolute() else root_dir / candidate
        if path_exists(resolved):
            return AssetRuntime(
                asset_root=resolved,
                placeholder_mode=False,
                warnings=(),
            )

    warning = (
        "No asset root found in configured candidates. "
        "Running with placeholder rendering mode."
    )
    return AssetRuntime(
        asset_root=None,
        placeholder_mode=True,
        warnings=(warning,),
    )
