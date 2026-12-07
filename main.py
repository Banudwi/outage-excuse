"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

A program in the program/v1 harness pattern: it writes one excuse of at
most 180 characters to /output/entry.txt — the thing blamed, the detail
that makes it sound true, in a deadpan tone. The output is fixed text: no
randomness, no network, no input files, so two runs produce the same file.
"""

import os

# The entry line itself: a deadpan incident excuse — the migration ran
# against a staging connection string that has pointed at production since
# Tuesday, and neither the string nor the narrator objected.
ENTRY = "Root cause: the migration ran against the staging connection string, which has pointed at production since Tuesday. The string did not complain, and neither did I."

MAX_CHARS = 180


# Deterministic by design: ENTRY is a fixed string literal, so every run
# writes the exact same bytes and the sha256 never changes.
def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: mirror it next to the program.
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
