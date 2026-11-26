"""Rejected Olympic Sports.

Writes one funny single-line sport the Olympics turned down to
/output/entry.txt. Deterministic: the same single line, every run.
"""

import os

ENTRY = (
    "Synchronised Sighing: four athletes sigh in perfect unison; "
    "gold goes to the one who sounds most like a Monday morning."
)


def main() -> None:
    # Guard the gate: one line, 1-200 characters, never only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Self-check: read the file back and verify it is exactly what we wrote.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"
    assert written.count("\n") == 1, "entry.txt must be exactly one line"
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()


if __name__ == "__main__":
    main()
