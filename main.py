# SPDX-License-Identifier: 0BSD
"""Write the two-line reusable image prompt to /output/entry.txt.

The prompt fixes only what travels across subjects: a 35mm frame at
eye level, late light raking in from the left, and a plain wall. That
low side light forces one detail every subject casts, a long shadow
reaching the right edge, named on the second line. The whole file is
138 characters, inside the 140-character gate.
"""

import os

# Intent: light from the left, shadow to the right -- the direction
# pair is the forced detail, so the two lines must stay consistent.
ENTRY = (
    "Any subject, 35mm photo, eye-level, late light raking from left, "
    "plain wall, long shadow to right edge\n"
    "Long shadow reaching the right edge"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
