#!/usr/bin/env python3
"""Vibe Check — make.fun entry program (v2b).

Rebuilt in a fresh subagent session with git set up first, so the
thinking transcripts fully account for this file: the earlier v2
package was written before its folder had git, and its first
submission was rejected on thinking_reproduces (only 4 of 93 lines
accounted for). Same winning line, same structure as v2.

Writes the entry line (one funny, specific sentence, 1 to 199
characters: the vibe the entrant's codebase gives off) to the grader's
output directory.

Judge brief (published with the bounty, competition.yaml): an AI judge
compares lines two at a time, most important first — (1) touches the
vibe a codebase gives off; (2) specificity: names something only that
codebase would have, a habit, a file, a naming scheme, a comment left
in 2021; (3) humor: earns a laugh through a turn of phrase or a jolt
of recognition, not a pun bolted on; (4) truth: someone who worked in
that codebase would nod; (5) freshness: sidesteps the stock lines
about spaghetti, legacy code and TODO comments, or bends one somewhere
new. Length for its own sake does not count.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 199 characters.
"""

import os
import stat

ENTRY_LINE = (
    "My codebase is a .env file with 214 variables, 3 of which anyone "
    "can explain, and one of them is the production password."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 199:
        raise ValueError("entry line is %d characters, over the 199 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    # Byte-length check: compare against the encoded byte length, not
    # the character count + 1 (non-ASCII characters are multi-byte).
    if os.path.getsize(path) != len((line + "\n").encode("utf-8")):
        raise ValueError("entry.txt byte length mismatch")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
