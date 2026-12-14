#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes the single line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output
in the grader sandbox).
"""

import os

LINE = (
    "Sir, you've marked 214 emails URGENT this year, including the "
    "Christmas lunch menu, so when the server died at 6:04 p.m. "
    "Friday, we assumed it was soup."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
