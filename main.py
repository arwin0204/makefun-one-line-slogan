"""One-Line Slogan for make.fun — entry program.

Writes a single catchy slogan for make.fun to /output/entry.txt.
Deterministic: same bytes on every run, no network, no randomness,
no input files, no environment dependence.
"""

import os
from pathlib import Path

SLOGAN = "make.fun: build, battle, bank."


def main() -> None:
    # Self-check against the sealed gate before writing: 1-140 chars,
    # one line, not only whitespace. Fail loudly instead of emitting
    # an entry the gate would refuse.
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    assert "\n" not in SLOGAN, "slogan must be a single line"
    assert SLOGAN.strip(), "slogan must not be only whitespace"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the slogan, 30 bytes.
    output_path.write_text(SLOGAN, encoding="utf-8")


if __name__ == "__main__":
    main()
