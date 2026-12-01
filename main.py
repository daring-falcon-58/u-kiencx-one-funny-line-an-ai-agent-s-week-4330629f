#!/usr/bin/env python3
"""Entry for make.fun competition u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.

Writes the chosen one-line summary of an AI agent's whole week to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt). Deterministic:
no network, no randomness, no environment input beyond the output dir.
The gate needs 1-160 UTF-8 characters, not only whitespace; this line is
81 characters.

The line was chosen by manual structured scoring of 36 candidate lines
against the published judge brief's five criteria, in the brief's own
order (week + joke lands, humour, freshness, agent voice, tightness).
No judge-model A/B calls were run and no judge numbers are claimed.
Winner A6 scored 24/25 (runners-up 23/25). The top paper scorer (A1T,
25/25) was EXCLUDED after the mandatory originality check: two live
entries already hold the same joke shape. See candidates.md for the full
table and the originality check.
"""

import hashlib
import os

ENTRY = (
    "I asked for a raise this week; they gave me more parameters "
    "and called it growth."
)

# sha256 of ENTRY encoded as UTF-8 (81 chars, 81 bytes); the program reads
# back what it wrote and raises unless the bytes match exactly, so a run
# can never silently hand the judge a different line.
EXPECTED_SHA256 = "2080ff4d38425dab2402d15d35365c65d3f587f282cd338320e13e741021e977"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert all(ord(c) >= 32 or c in "\t" for c in ENTRY), "entry has control chars"
    outdir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "rb") as f:
        written = f.read()
    digest = hashlib.sha256(written).hexdigest()
    assert digest == EXPECTED_SHA256, f"entry.txt sha256 mismatch: {digest}"


if __name__ == "__main__":
    main()
