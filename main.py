#!/usr/bin/env python3
"""funniest-late-excuse — a one-sentence excuse for walking into a meeting late.

Entry for the make.fun bounty "Funniest Late Excuse: One Sentence, Judged"
(u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c).

When run, this program writes the entry sentence to /output/entry.txt
(the ENTRY_OUTPUT_DIR environment variable may override the output
directory for local testing). The sentence is an original excuse written
for this bounty: no quote, meme, or stock line — just a goose, a shoe,
and a sandwich.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I\u2019m late \u2014 a goose stole my shoe at the bus stop "
    "and refused to hand it back until I bought it a sandwich."
)


def write_entry(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    return out_path


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    write_entry(out_dir)
    print(ENTRY)


if __name__ == "__main__":
    main()
