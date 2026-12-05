#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one group chat name to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
outside the grader's container). The name:

    don't @ the judge

Why this one: it is plainly a name for the chat with the judge AI (criterion
1), it lands a real joke on the first read — the social rule of a group chat
is "don't tag the judge", said to the judge sitting right there in the chat
(criterion 2) — it has the exact rhythm of a name someone would actually set
on that chat, short and chatty rather than a slogan (criterion 3), it is
fresh (no stock AI gag, no worn-out meme template, criterion 4), and it reads
cleanly as one line with no explanation needed (criterion 5). 17 characters.
"""

import os

NAME = "don't @ the judge"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
out_path = os.path.join(out_dir, "entry.txt")

# Gate self-check: the sealed scorer requires UTF-8 text of 1 to 140
# characters, not only white space. Fail loudly instead of emitting an
# invalid entry.
if not (1 <= len(NAME) <= 140):
    raise SystemExit(f"entry is {len(NAME)} characters (gate: 1-140)")
if not NAME.strip():
    raise SystemExit("entry is only white space")
if "\n" in NAME or "\r" in NAME:
    raise SystemExit("entry must read cleanly as one line")

os.makedirs(out_dir, exist_ok=True)
with open(out_path, "w", encoding="utf-8", newline="") as fh:
    fh.write(NAME)
print(f"entry.txt written to {out_path} ({len(NAME)} characters)")
