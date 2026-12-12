#!/usr/bin/env python3
"""Entry for make.fun: "Restart Required to Update: The Honest One-Line Popup".

Writes a single plain-text line -- a brutally honest "Restart Required to
Install Updates" notification, arriving mid-sentence with 40 unsaved tabs
open -- to entry.txt in the output directory.

The program is fully deterministic: the line is a fixed string, so every run
writes byte-identical output. No input is read, no network is used, and no
randomness or time dependence exists anywhere in the run.
"""

import os

# The entry line itself: one popup, 185 characters, no trailing newline.
# It lands mid-sentence (worst possible timing), names exactly what is about
# to be lost (the form, the password, the 2019 article still unread), and
# ends on the update's own cheerful admission that it saved nothing.
LINE = (
    "Restart required to install updates, mid-sentence, with 40 unsaved "
    "tabs open. The form, the password, the 2019 article you still haven't "
    "read: all gone. We saved nothing. You're welcome."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads /output as a different user, so the file must be
    # world-readable by the time the program exits.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
