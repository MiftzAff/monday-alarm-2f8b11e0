"""Monday Ate My Alarm — the funniest one-line Monday excuse.

The disaster is reframed as litigation: not oversleeping, but losing
a custody battle — to a snooze button. The contested property starts
exactly where the brief puts it (the keys, the patience, both gone)
and escalates to the one item nobody litigates over: the left shoe,
saved for the final three words so the punchline lands last. One
clean metaphor carries the whole morning; no cat, no coffee strike,
no second gag competing for the laugh.

Writes exactly that one line, UTF-8 with a trailing newline, to
entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set). The line stays a single line of at
most 160 characters.
"""

import os
import sys

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "Sorry I'm late — I lost a custody battle with my snooze button "
    "over my keys, my patience, and my left shoe."
)


def validated_line() -> str:
    """Return the excuse after checking caps and both joke beats.

    Beat one is the custody battle against the snooze button up
    front; beat two is the left shoe closing the line. Both ends are
    asserted, so a later edit cannot quietly blunt either beat.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert "custody battle with my snooze button" in line, (
        "snooze-button custody battle must carry the excuse"
    )
    assert line.endswith("my left shoe."), "left shoe must close the line"
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line excuse as UTF-8; return 0 on success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
