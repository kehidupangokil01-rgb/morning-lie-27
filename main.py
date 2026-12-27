#!/usr/bin/env python3
"""The lie told every morning, in one sentence.

Assumptions mapped: resting eyes is not sleeping, being dressed
means being ready, tomorrow-me will fix it, the bus waits.
Banned obvious punchlines: five more minutes, coffee will save
me, gym tomorrow. Kept scene: lie timestamped 6:12 fully
dressed, consequence already happened by 7:03, bus gone, shirt
creased, apology debt handed to tomorrow-me last.
"""

import os
from pathlib import Path

LINE = (
    "Just resting my eyes till 6:40, I said at 6:12 fully "
    "dressed; at 7:03 the bus was gone, my shirt had a pillow "
    "crease, and tomorrow-me owed the apology."
)
CAP = 240


def checked_line() -> str:
    """Validate cap, lie first, timestamps, consequence last."""
    assert len(LINE) <= CAP
    assert 120 <= len(LINE) <= 170, "winner byte range"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.startswith("Just resting my eyes"), "lie first"
    assert "6:12" in LINE and "7:03" in LINE
    assert "bus was gone" in LINE, "consequence already happened"
    assert LINE.endswith("owed the apology."), "punchline last"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
