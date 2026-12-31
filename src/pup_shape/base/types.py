"""Typed records."""

from dataclasses import dataclass

from pup_core.paths.traverse import PathIssue

__all__ = ["ProjectShape", "ShapeConfig"]


@dataclass(frozen=True)
class ShapeConfig:
    """Directories to omit or collapse when showing a project."""

    excluded_directories: frozenset[str]
    collapsed_directories: frozenset[str]


@dataclass(frozen=True)
class ProjectShape:
    """Sorted project paths and any directories that could not be read."""

    paths: tuple[str, ...]
    errors: tuple[PathIssue, ...]
