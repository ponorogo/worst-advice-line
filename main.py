#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Worst Advice You Ever
Actually Followed".

Writes one confessional line (at most 140 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

# The confession: sincere advice, a blunt specific insult, then two
# short escalating costs — she is marrying the brother, and the writer
# has to stand up as his best man.
LINE = (
    "'Just be honest with her,' my brother said; I told my date her laugh "
    "was a car alarm. She's marrying him in June. I'm his best man."
)


def main() -> None:
    # The gate accepts exactly one line of 1..140 characters; fail loudly
    # here rather than silently submitting an invalid entry.
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be one line of <=140 chars, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
