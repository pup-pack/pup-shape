"""Command modules.

Each command module exposes a stable run(...) -> int entry point.

The CLI parser lives in pup_shape.cli.
Behavior lives here.
"""

from pup_shape.commands import shape

__all__ = ["shape"]
