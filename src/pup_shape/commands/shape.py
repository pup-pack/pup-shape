"""Show how a project is organized."""

from pathlib import Path

from pup_core.inspect.detect import resolve_repository_root

from pup_shape.config import load_config
from pup_shape.inspect_shape import inspect_shape
from pup_shape.write_terminal import print_shape

__all__ = ["run"]


def run(*, root: Path | None = None) -> int:
    """Show the organization of a project.

    Args:
        root: Project root. If None, detect the current repository root.

    Returns:
        Process exit code. Zero means every included directory was read.
    """
    project_root = resolve_repository_root(root)
    shape = inspect_shape(project_root, load_config(project_root))
    print_shape(shape)

    return 1 if shape.errors else 0
