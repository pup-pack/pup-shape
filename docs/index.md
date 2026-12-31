# pup-shape

<img
src="./images/pup.png"
alt="pup logo"
width="110">

`pup-shape` displays the organization of a project while omitting
generated, cached, and temporary content.

The flat list of paths is useful for sharing project structure with
documentation, students, and AI assistants.

## Show a Project

```shell
# show the current project
uvx pup-shape@latest

# show a project in another folder
uvx pup-shape@latest --root C:\Repos\my-project

# show the version
uvx pup-shape@latest --version
```

The command is the same on Windows, macOS, and Linux.
It is read-only.

Example output:

```text
.github/
.github/workflows/
.github/workflows/links.yml
.gitignore
docs/
docs/app/
docs/app/assets/
docs/index.md
pyproject.toml
README.md
src/
src/my_project/
src/my_project/__init__.py
tests/
tests/test_main.py
```

Paths are sorted, relative to the project root, and use forward slashes.
A trailing `/` marks a directory.
Hidden, untracked, and empty directories are included.

The project root is the nearest parent directory containing `.git`,
or the current directory if there is none.

A successful run returns exit code `0`.
An invalid configuration or unreadable directory is reported
and returns a nonzero exit code.

## Omitted Content

Generated, cached, and temporary directories such as `.git`, `.venv`,
`__pycache__`, `build`, `dist`, `node_modules`, and `site`
are excluded at any depth.
Names are compared without regard to case.
A file with an excluded name is also omitted.

The contents of `docs/app/assets` are collapsed:
the directory is shown, but not what is in it.

Symbolic links and directory junctions are shown but not followed.

## Optional Configuration

Most projects need no configuration.
To omit more, add `shape.config.toml` to the project root:

```toml
# Project-specific additions to PUP Shape defaults.

# Directory names, matched at any depth.
excluded_directories = []

# Paths relative to the project root, with forward slashes.
collapsed_directories = [
    "assets/MandArt_Catalog",
    "public/pkg",
]
```

These settings extend the shared defaults.

`shape.config.toml` replaces the `shape.config.psd1` file used by
`shape.ps1` and `shape.sh`.
Move any custom entries before removing the old scripts.

## See Also

- [API](./api.md)
- [Contributing](https://github.com/pup-pack/pup-shape/blob/main/CONTRIBUTING.md)

## PUP Pack

This command-line tool is part of the
[Professional Upkeep of Projects (PUP) tools](https://github.com/pup-pack).
