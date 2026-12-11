#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (52 characters) to /output/entry.txt: the laptop's last
words at 1% battery. The joke: in its dying second the laptop sends the
owner's unsent resignation draft to the boss. The punchline is the last
word of the line -- the filename 'resignation_FINAL_maybe' -- which makes
the consequence (an irreversible resignation) land without explanation.
"""

import os

LINE = "1%. I just sent your boss 'resignation_FINAL_maybe'."


def validate(line: str) -> str:
    """Enforce the bounty gate: 1-120 characters, not only whitespace.

    The gate refuses an entry outside that range, so fail loudly here
    instead of writing an invalid file. The line is written exactly as
    validated -- no trailing newline, no extra whitespace -- so the
    judged text is byte-for-byte the line above.
    """
    if not (1 <= len(line) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
