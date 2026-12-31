"""Shared shape defaults and optional project configuration."""

from pathlib import Path
import tomllib

from pup_core.paths.normalize import normalize_repo_path

from pup_shape.base.types import ShapeConfig

__all__ = [
    "CONFIG_FILE_NAME",
    "DEFAULT_COLLAPSED_DIRECTORIES",
    "DEFAULT_EXCLUDED_DIRECTORIES",
    "load_config",
]

CONFIG_FILE_NAME = "shape.config.toml"

# WHY: These directories contain generated, cached, downloaded, or temporary
#      content rather than authored project structure.
# OBS: Entries are names, matched at any depth.
DEFAULT_EXCLUDED_DIRECTORIES = frozenset(
    {
        ".cache",
        ".eggs",
        ".git",
        ".ipynb_checkpoints",
        ".lake",
        ".mypy_cache",
        ".nox",
        ".pytest_cache",
        ".pytype",
        ".ruff_cache",
        ".tox",
        ".venv",
        ".vscode-test",
        "__pycache__",
        "bin",
        "build",
        "coverage",
        "dist",
        "htmlcov",
        "node_modules",
        "out",
        "site",
        "target",
        "venv",
    }
)

# WHY: Some directories are useful to show as part of the project structure
#      but contain too many files to list individually.
# OBS: Entries are paths relative to the project root.
DEFAULT_COLLAPSED_DIRECTORIES = frozenset({"docs/app/assets"})


def load_config(root: Path) -> ShapeConfig:
    """Return the shared defaults extended by optional project configuration.

    Args:
        root: Project root that may contain shape.config.toml.

    Returns:
        Names and paths to omit or collapse, case-folded for comparison.

    Raises:
        ValueError: If shape.config.toml is invalid.
    """
    path = root / CONFIG_FILE_NAME
    data: dict[str, object] = {}

    if path.is_file():
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            raise ValueError(f"Invalid {CONFIG_FILE_NAME}: {path}: {exc}") from exc

    # WHY: A misspelled setting would otherwise be ignored without explanation.
    unknown = sorted(data.keys() - {"excluded_directories", "collapsed_directories"})
    if unknown:
        raise ValueError(f"Unknown setting in {path}: {', '.join(unknown)}")

    excluded = _read_entries(data, "excluded_directories", path)
    collapsed = _read_entries(data, "collapsed_directories", path)

    # WHY: Ignore case so results are the same on every operating system.
    return ShapeConfig(
        excluded_directories=frozenset(
            name.casefold() for name in DEFAULT_EXCLUDED_DIRECTORIES | excluded
        ),
        collapsed_directories=frozenset(
            name.casefold() for name in DEFAULT_COLLAPSED_DIRECTORIES | collapsed
        ),
    )


def _read_entries(data: dict[str, object], key: str, path: Path) -> frozenset[str]:
    """Return one configured list using normalized forward-slash paths."""
    value = data.get(key, [])
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{key} must be a list of strings: {path}")

    return frozenset(normalize_repo_path(item) for item in value)
