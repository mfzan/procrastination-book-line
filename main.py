#!/usr/bin/env python3
"""Write the one-line joke entry to /output/entry.txt.

The joke: a self-help book on procrastination that "works" precisely
because its owner keeps putting off reading it. The punchline lands in
the last clause, where never reading the book becomes the proof that
the book works.

The output file must contain exactly one line, with no trailing
newline, so the bytes on disk match the entry text character for
character. A trailing newline would add a 120th byte and change the
entry the judge reads, so the write is done in binary mode with no
extra terminator appended.
"""

import os
import sys

LINE = (
    "I bought a self-help book on procrastination; "
    "I'll read it tomorrow, or possibly never, "
    "which honestly proves it works."
)


def main() -> int:
    # Predictable file permissions regardless of the caller's umask.
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    data = LINE.encode("utf-8")
    # Binary mode, one write, no newline: the file is the line, nothing else.
    with open(path, "wb") as handle:
        handle.write(data)
    # The entry file itself must be world-readable (0644). Never chmod
    # /output itself: it is root-owned and chmod there fails with EPERM.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
