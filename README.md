# pup-shape: Professional Python Project: Show Project Shape

[![PyPI](https://img.shields.io/pypi/v/pup-shape?logo=pypi&label=pypi)](https://pypi.org/project/pup-shape/)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://pup-pack.github.io/pup-shape/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/pup-pack/pup-shape)
[![Python 3.15](https://img.shields.io/badge/python-3.15%2B-blue?logo=python)](https://github.com/pup-pack/pup-shape/blob/main/pyproject.toml)
[![uv managed](https://img.shields.io/badge/uv-managed-DE5FE9)](https://docs.astral.sh/uv/)
[![ty type checked](https://img.shields.io/badge/ty-type_checked-2F80ED)](https://docs.astral.sh/ty/)
[![Zensical docs](https://img.shields.io/badge/Zensical-docs-purple)](https://zensical.org/)
[![MIT](https://img.shields.io/badge/license-MIT-yellow.svg)](https://github.com/pup-pack/pup-shape/blob/main/LICENSE)

[![CI](https://github.com/pup-pack/pup-shape/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/pup-pack/pup-shape/actions/workflows/ci-python-zensical.yml)
[![Docs-Deploy](https://github.com/pup-pack/pup-shape/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/pup-pack/pup-shape/actions/workflows/deploy-zensical.yml)
[![Pre-Release](https://github.com/pup-pack/pup-shape/actions/workflows/pre-release.yml/badge.svg?branch=main)](https://github.com/pup-pack/pup-shape/actions/workflows/pre-release.yml)
[![Release](https://github.com/pup-pack/pup-shape/actions/workflows/release-pypi.yml/badge.svg)](https://github.com/pup-pack/pup-shape/actions/workflows/release-pypi.yml)
[![Links](https://github.com/pup-pack/pup-shape/actions/workflows/links.yml/badge.svg?branch=main)](https://github.com/pup-pack/pup-shape/actions/workflows/links.yml)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-brightgreen.svg)](https://github.com/pup-pack/pup-shape/security)

<!-- markdownlint-disable MD033 (html) -->

<img
src="https://raw.githubusercontent.com/pup-pack/pup-shape/main/docs/images/pup.png"
alt="pup logo"
width="110">

<!-- markdownlint-enable MD033 (html) -->

> Show how a project is organized

Part of the PUP Pack (Professional Upkeep of Projects).

## Purpose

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

## Annotations

[.annotations/annotations.md](https://github.com/pup-pack/pup-shape/blob/main/.annotations/annotations.md)

## Changelog

[CHANGELOG.md](https://github.com/pup-pack/pup-shape/blob/main/CHANGELOG.md)

## Citation

[CITATION.cff](https://github.com/pup-pack/pup-shape/blob/main/CITATION.cff)

## Contributing

[CONTRIBUTING.md](https://github.com/pup-pack/pup-shape/blob/main/CONTRIBUTING.md)

## Documentation

[Documentation](https://pup-pack.github.io/pup-shape/)

## License

[MIT](https://github.com/pup-pack/pup-shape/blob/main/LICENSE)

## PUP Pack

This command-line tool is part of the
[Professional Upkeep of Projects (PUP) tools](https://github.com/pup-pack).
