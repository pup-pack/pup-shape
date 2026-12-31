"""Terminal reporting."""

import sys

from pup_shape.base.types import ProjectShape

__all__ = ["print_shape"]


def print_shape(shape: ProjectShape) -> None:
    """Print project paths, one per line, and report unreadable directories."""
    # WHY: Print only paths so the output can be copied and shared as is.
    for path in shape.paths:
        print(path)

    for issue in shape.errors:
        print(f"[pup-shape] ERROR: {issue.path}: {issue.reason}", file=sys.stderr)
