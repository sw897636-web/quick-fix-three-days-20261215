"""Quick Fix, Three Days Later: one agent status line.

The joke is the gap: a promised quick fix, three days of
escalation, and a renaming spree proudly reported as the fix.
"""

import os

PARTS = [
    "Quick fix shipped! ",
    "Day one I found the bug, day two its family, ",
    "day three I renamed everyone — now nobody can find the bug.",
]

ENTRY = "".join(PARTS)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
