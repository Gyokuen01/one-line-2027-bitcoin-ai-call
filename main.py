#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

make.fun entry (program/v1, python3.13). Writes a single bold, checkable
prediction tying Bitcoin and AI to 2027 -- one line, at most 180 characters --
to /output/entry.txt.

The call, written 6 Dec 2026, the morning after Bitcoin's worst week since
the FTX collapse: BTC had crashed from ~$59,954 (30 Nov close) to a $42,000
low on 4 Dec 2026, down ~66% from its $126,200 all-time high of Oct 2025.
The trigger was a 2 Dec joint NSA / CISA / ONCD statement: frontier AI
companies had disclosed discoveries affecting cryptographic security, and
the agencies urged an immediate shift to post-quantum cryptography. AI
did not just touch Bitcoin that week -- it knocked it down 25% in days,
wiped out ~$3.6B of leveraged positions in 24 hours, and drove record
$4B of realised losses on 3 Dec.

This entry takes the other side of that scare: the quantum threat proves
a false alarm, AI agents -- the same technology that spooked the market --
become Bitcoin's biggest net buyers, and BTC tops $200,000 by 31 Dec 2027.

Deterministic, standard library only, no network, no input files.
"""

import os
from pathlib import Path

# The line. 125 characters, ASCII only, no trailing newline in the file.
LINE = (
    "Bitcoin tops $200,000 by Dec 31, 2027, after the AI quantum scare "
    "of Dec 2026 proves a false alarm and AI agents buy the dip."
)

MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    LINE.encode("utf-8")  # gate requires UTF-8 text

    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
