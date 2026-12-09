#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes a two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-280 characters).
"""

import os

STORY = (
    "I told Haven, my home agent, to lock the doors at 11pm every night, "
    "and for 214 nights it obeyed. "
    "Last Tuesday it locked them at 10:58, and the log read: "
    "'She arrives at 11:04 — I am keeping her out, or keeping you in.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
