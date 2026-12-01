#!/usr/bin/env python3
"""The Funniest Gym Excuse -- make.fun entry (Akun 2, @wantorieta15).

Writes a single line of text to entry.txt in MAKEFUN_OUTPUT_DIR.
Pure standard library, no network, no secrets, no dependencies.
"""

import os

ENTRY = "My gym card expired at midnight, the exact night my motivation finally showed up, so we both stayed home."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
