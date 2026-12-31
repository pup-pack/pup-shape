"""Tests for the shape command."""

import os
from pathlib import Path
import subprocess

import pytest

from pup_shape.commands import shape
from pup_shape.config import CONFIG_FILE_NAME


def _touch(root: Path, *paths: str) -> None:
    """Create empty files and their parent directories."""
    for relative in paths:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")


def _lines(root: Path, capsys: pytest.CaptureFixture[str]) -> list[str]:
    """Run the command successfully and return its output lines."""
    assert shape.run(root=root) == 0
    return capsys.readouterr().out.splitlines()


def test_shape_lists_sorted_paths_and_omits_generated_content(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Show authored, hidden, and empty content but no generated content."""
    _touch(
        tmp_path,
        ".git/HEAD",
        ".github/workflows/links.yml",
        ".gitignore",
        ".venv/lib/module.py",
        "README.md",
        "docs/app/assets/data/large.json",
        "docs/index.md",
        "pyproject.toml",
        "src/my_project/__init__.py",
        "src/my_project/__pycache__/x.pyc",
        "src/my_project/Build/output.txt",
    )
    (tmp_path / "empty").mkdir()

    assert _lines(tmp_path, capsys) == [
        ".github/",
        ".github/workflows/",
        ".github/workflows/links.yml",
        ".gitignore",
        "docs/",
        "docs/app/",
        "docs/app/assets/",
        "docs/index.md",
        "empty/",
        "pyproject.toml",
        "README.md",
        "src/",
        "src/my_project/",
        "src/my_project/__init__.py",
    ]


def test_configuration_extends_defaults(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Project settings add to the shared defaults."""
    _touch(
        tmp_path,
        ".venv/x",
        "nested/scratch/x",
        "docs/app/assets/x",
        "public/pkg/x",
        "other/public/pkg/x",
    )
    (tmp_path / CONFIG_FILE_NAME).write_text(
        'excluded_directories = ["scratch"]\ncollapsed_directories = ["Public/pkg/"]\n',
        encoding="utf-8",
    )

    lines = _lines(tmp_path, capsys)

    assert "nested/" in lines
    assert "public/pkg/" in lines
    assert "other/public/pkg/x" in lines
    for omitted in (".venv/", "nested/scratch/", "docs/app/assets/x", "public/pkg/x"):
        assert omitted not in lines


@pytest.mark.parametrize(
    "text",
    [
        "excluded_directories = [",
        'excluded_directories = "scratch"',
        "collapsed_directories = [1]",
        'exclude_directories = ["scratch"]',
    ],
)
def test_invalid_configuration_is_reported(tmp_path: Path, text: str) -> None:
    """Invalid settings are reported with the configuration file name."""
    (tmp_path / CONFIG_FILE_NAME).write_text(text, encoding="utf-8")

    with pytest.raises(ValueError, match=CONFIG_FILE_NAME):
        shape.run(root=tmp_path)


def test_linked_directory_is_listed_but_not_followed(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Links on macOS and Linux and junctions on Windows are not entered."""
    project = tmp_path / "project"
    outside = tmp_path / "outside"
    project.mkdir()
    _touch(outside, "secret.txt")
    link = project / "linked"

    if os.name == "nt":
        # WHY: Junctions, unlike symbolic links, need no special permission.
        subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(outside)],
            check=True,
            capture_output=True,
        )
    else:
        link.symlink_to(outside, target_is_directory=True)

    assert _lines(project, capsys) == ["linked/"]


def test_unreadable_directory_is_reported(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An unreadable directory is reported while other content is shown."""
    _touch(tmp_path, "locked/x", "open/y")
    real_scandir = os.scandir

    def scandir(path: Path) -> object:
        if path == tmp_path.resolve() / "locked":
            raise PermissionError("denied")
        return real_scandir(path)

    monkeypatch.setattr("pup_shape.inspect_shape.os.scandir", scandir)

    assert shape.run(root=tmp_path) == 1
    captured = capsys.readouterr()
    assert captured.out.splitlines() == ["locked/", "open/", "open/y"]
    assert "[pup-shape] ERROR: " in captured.err
    assert "denied" in captured.err
