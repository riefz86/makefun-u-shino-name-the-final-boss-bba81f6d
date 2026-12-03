#!/usr/bin/env python3
"""Entry for make.fun bounty 'Name the Final Boss'.

Writes one original final-boss name to /output/entry.txt.
The gate requires UTF-8 text of 1 to 60 characters, not only whitespace.
"""

import os

BOSS_NAME = "Qorvath the Starless"


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)
    # Self-check gate: read the file back and verify it exactly matches
    # the intended entry (1 line, 1-60 chars, not only whitespace).
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == BOSS_NAME, "round-trip mismatch: %r" % written
    assert 1 <= len(written) <= 60, "entry length out of gate: %d" % len(written)
    assert written.strip(), "entry is only whitespace"
    assert "\n" not in written, "entry must be a single line"
    print("entry OK (%d chars): %s" % (len(written), written))


if __name__ == "__main__":
    main()
