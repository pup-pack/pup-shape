"""Read-only inspection of project organization."""

import os
from pathlib import Path

from pup_core.paths.traverse import PathIssue, is_link

from pup_shape.base.types import ProjectShape, ShapeConfig

__all__ = ["inspect_shape"]


def inspect_shape(root: Path, config: ShapeConfig) -> ProjectShape:
    """List project paths without descending into omitted content.

    Links and junctions are listed but not followed.
    Unreadable directories are recorded, and other directories continue.

    Args:
        root: Project root to inspect.
        config: Directories to omit or collapse.

    Returns:
        Sorted relative paths using forward slashes. Directories end with a slash.
    """
    paths: list[str] = []
    errors: list[PathIssue] = []

    # WHY: pup-core walk_tree visits every directory.
    #      Prune here so .venv and node_modules are never entered.
    pending = [root]
    while pending:
        directory = pending.pop()
        try:
            with os.scandir(directory) as entries:
                children = [Path(entry.path) for entry in entries]
        except OSError as exc:
            errors.append(PathIssue(directory, str(exc)))
            continue

        for child in children:
            if child.name.casefold() in config.excluded_directories:
                continue

            relative = child.relative_to(root).as_posix()
            try:
                is_directory = child.is_dir()
                linked = is_link(child)
            except OSError as exc:
                errors.append(PathIssue(child, str(exc)))
                continue

            # WHY: A trailing slash distinguishes directories from files.
            paths.append(f"{relative}/" if is_directory else relative)

            if (
                is_directory
                and not linked
                and relative.casefold() not in config.collapsed_directories
            ):
                pending.append(child)

    return ProjectShape(
        paths=tuple(sorted(paths, key=lambda path: (path.casefold(), path))),
        errors=tuple(errors),
    )
