#!/usr/bin/env python3
"""Write the round-2 one-line late-for-work excuse to entry.txt.

Deterministic: no clock, no randomness, no network, no unordered iteration.
Reads the output dir from MAKEFUN_OUTPUT_DIR (fallback /output) and creates
it if missing. Never chmods the output directory itself (the grader owns it
and chmod on it fails EPERM); only the entry.txt file is chmodded, to 0o644.
"""

import os

LINE = "The lift stopped at every floor to introduce me to the neighbours, and by floor six I was added to the family group chat."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
