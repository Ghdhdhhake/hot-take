#!/usr/bin/env python3
"""Hot Take — make.fun entry.

The contest asks for one line of 1 to 199 characters: the entrant's
most controversial but true take on AI coding agents, stated as a
single sentence with no hedging. The sealed scorer only accepts 1 to
199 characters, so the assert below enforces that cap before any
file is written.

The take is controversial and specific rather than a safe platitude:
the best AI coding agents already write better code than most
juniors, and the only reason seniors still feel safe is that nobody
has asked an agent to sit through a three-hour planning meeting yet.
One sentence, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: agents out-code juniors; only the meetings save the seniors.
# 198 characters, one character under the gate: the take is stated
# flat, with no hedge, because hedging is what the contest penalises.
ENTRY = "The best AI coding agents already write better code than most juniors, and the only reason seniors still feel safe is that nobody has asked an agent to sit through a three-hour planning meeting yet."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
