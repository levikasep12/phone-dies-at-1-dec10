#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one single-line joke about a phone dying at 1% battery to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 140
characters. The joke is a fixed string, so the program is
deterministic: every run writes byte-identical output.
Standard library only; no network, no input files, and no
dependence on the working directory.
"""

import os

JOKE = (
    "At 1%, my phone switched itself to airplane mode, "
    "looked at the charger, and whispered, 'Tell the "
    "group chat I read everything.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
