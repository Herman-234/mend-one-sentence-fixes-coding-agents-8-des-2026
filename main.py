#!/usr/bin/env python3
"""One-sentence system prompt fix for coding agents.

Writes a single paste-ready system prompt line to /output/entry.txt
for make.fun bounty u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.
"""

import os

ENTRY = (
    "Before writing any code, run the failing test first; "
    "if no test exists, write one that reproduces the bug, "
    "then make it pass. Never claim a fix you have not run."
)

# Gate from the bounty rules: entry must be 1-200 UTF-8 chars, not only whitespace.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.count(".") >= 1, "entry must be a sentence"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
