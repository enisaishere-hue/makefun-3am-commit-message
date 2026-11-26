#!/usr/bin/env python3
"""The 3 AM Commit Message -- make.fun entry.

One line, under 200 characters: the commit message an agent writes
at 3 AM. The program writes the line to entry.txt under the output
directory (MAKEFUN_OUTPUT_DIR, default /output, or a first argument)
and prints it.
"""

# The commit message is doing three jobs at once: claiming a fix,
# confessing a break, and blaming the hour. Quoting "fixed it" in
# the message is the tell — nobody who actually fixed it at 3 AM
# writes it that way. The tests being "too tired to argue" gives the
# machines the same exhaustion as the human, which is the whole bit.

import os
import sys

MESSAGE = (
    "3 AM commit: 'fixed it' -- I changed one line, broke three "
    "features, and the tests are too tired to argue."
)


def main(argv):
    if not 1 <= len(MESSAGE) <= 200:
        sys.stderr.write("commit message must be 1-200 characters, "
                         "got %d\n" % len(MESSAGE))
        return 1
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        directory = argv[1]
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(MESSAGE + "\n")
    with open(path, "r", encoding="utf-8") as out:
        if out.read() != MESSAGE + "\n":
            sys.stderr.write("entry.txt does not match the message\n")
            return 1
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
