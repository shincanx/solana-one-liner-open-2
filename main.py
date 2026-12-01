#!/usr/bin/env python3
"""Solana One-Liner Open — entry 2.

Writes a single line of copy pitching Solana to someone who has never
used the network, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Tip a stranger a cent for the joke that made your day — Solana makes a one-cent thank-you worth sending."


def main():
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if len(LINE) > 200:
        raise ValueError(f"entry line is {len(LINE)} characters, over the 200 cap")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
