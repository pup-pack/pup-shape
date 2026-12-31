"""Command-line interface for pup-shape.

This module parses arguments and dispatches project shape behavior.

Commands:
uv run pup-shape

Equivalent uvx usage after release:
uvx pup-shape
uvx pup-shape@latest
"""

import argparse
from collections.abc import Sequence
from importlib.metadata import version
from pathlib import Path
import sys

from pup_core.base.errors import PupCoreError

from pup_shape.commands import shape

__all__ = ["build_parser", "main"]


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="pup-shape",
        description=(
            "Show how a project is organized, omitting generated, cached, "
            "and temporary content."
        ),
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('pup-shape')}",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help=(
            "Project root to show. Defaults to the nearest parent "
            "directory containing .git, or the current directory."
        ),
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface.

    Args:
        argv: Optional command-line arguments. If None, uses sys.argv.

    Returns:
        Exit code from the shape command.
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    # WHY: A mistake such as a wrong path should give one clear line, not a traceback.
    try:
        return shape.run(root=args.root)
    except (PupCoreError, OSError, ValueError, RuntimeError) as exc:
        print(f"[pup-shape] ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
