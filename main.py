"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes exactly one line (1-160 characters) to /output/entry.txt.
Chosen from 35 variants by pairwise judging against the published
criteria: Monday-morning-disaster excuse, first-read laugh, specific
and lived-in, one breath, natural to text.
"""
import os

ENTRY = (
    "Monday update: my alarm rang in a dream, I snoozed it there, and "
    "woke up to find real me had also agreed to those terms."
)


MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
