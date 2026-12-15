"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one fixed excuse line to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

from pathlib import Path

ENTRY = (
    "Sorry — I joined a 9 AM call, just the wrong one, "
    "and nodded at strangers like I belonged there."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
