#!/usr/bin/env python3
"""Indonesia in One Line.

A tiny deterministic program: it writes a single-sentence invitation
to Indonesia to /output/entry.txt.

No network, no randomness, no clock, no secrets — the line is fixed
in this file, so two runs produce byte-identical output.

The line is 149 characters, one sentence, one period.
"""

import os
from pathlib import Path

LINE = (
    "Wake in Ubud to mist over rice terraces, a volcano on the horizon, "
    "and nasi goreng cheaper than your coffee back home — Indonesia is "
    "one flight away."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 280 characters, not only whitespace, exactly one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.count(".") == 1
    assert "Indonesia" in LINE and "Ubud" in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
