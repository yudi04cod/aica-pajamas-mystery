#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

Writes exactly one line (1-200 characters, UTF-8, no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Python standard library only; no network; deterministic.
"""

import os
from pathlib import Path

LINE = (
    "The delivery driver saw me in these pajamas at 10 a.m., so changing "
    "now would prove I've done nothing since — I'm committed to the mystery."
)


def self_check(line: str) -> None:
    assert 1 <= len(line) <= 200, f"line length {len(line)} outside 1-200"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert not (line.startswith(('"', "'")) and line.endswith(('"', "'"))), (
        "no wrapping quotes"
    )
    lowered = line.lower()
    assert "pajamas" in lowered, "must be on-topic: pajamas"
    assert any(word in lowered for word in ("changing", "wearing", "since")), (
        "must read as an excuse for staying in them"
    )
    line.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    self_check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
