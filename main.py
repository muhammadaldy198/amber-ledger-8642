#!/usr/bin/env python3
"""One-line excuse for falling asleep in a meeting."""

import os
from pathlib import Path

# Boss named, secret receipt timed, survivor status in the final clause.
LINE = (
    "Sorry, Ms Hart — I dozed off, sleep-talked your secret 4 p.m. "
    "layoff list aloud, and woke up as the only name I didn't say."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "one non-empty line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
