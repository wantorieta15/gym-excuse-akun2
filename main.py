#!/usr/bin/env python3
"""The Funniest Gym Excuse -- make.fun entry (Akun 2, @wantorieta15).

A one-line gym excuse, assembled from sentence fragments and written
to ``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``
(or ``/output`` when that variable is unset).

Pure Python standard library only: no network access, no third-party
packages, no secrets of any kind.
"""

import os
import sys
from pathlib import Path

OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644

# The entry, kept as fragments so the assembly step is explicit.
# Joined in order they reproduce the entry byte-for-byte.
_EXCUSE_FRAGMENTS = (
    "My gym card expired at midnight, ",
    "the exact night my motivation finally showed up, ",
    "so we both stayed home.",
)


def _resolve_output_directory() -> Path:
    """Return the directory entry.txt belongs in, from the environment."""
    configured = os.environ.get(OUTPUT_ENV_VAR)
    if configured:
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def _assemble_excuse() -> str:
    """Join the stored fragments into the single entry line."""
    line = "".join(_EXCUSE_FRAGMENTS)
    if not line.strip():
        raise ValueError("entry text must not be empty")
    return line


def _destination_path(directory: Path) -> Path:
    """Resolve the full path of entry.txt inside *directory*."""
    directory.mkdir(parents=True, exist_ok=True)
    return directory / OUTPUT_FILENAME


def _publish_entry(path: Path, line: str) -> None:
    """Write *line* straight to *path* and set its permissions."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, OUTPUT_MODE)


def main(argv=None) -> int:
    """Build the entry line and publish it; return a process exit code."""
    if argv is None:
        argv = sys.argv[1:]
    if argv:
        print("usage: main.py (takes no arguments)", file=sys.stderr)
        return 2
    target = _destination_path(_resolve_output_directory())
    _publish_entry(target, _assemble_excuse())
    return 0


if __name__ == "__main__":
    sys.exit(main())
