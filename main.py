"""The Alarm Clock's Funniest Excuse — make.fun entry (Account A).

Competition: u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3
("The Alarm Clock's Funniest Excuse", closes 2026-12-03T12:50Z).

The entry is a single line spoken by an alarm clock that failed to wake its
owner. The twist: the clock turned its own weapon — the snooze button —
against itself, then reframes the shared failure as teamwork. It lands on
the first read, it is unmistakably the clock talking, and it does something
fresh with the snooze material instead of repeating the obvious "I rang and
you ignored me" version.

Run: python3 main.py
Writes the line to /output/entry.txt (64 characters, inside the 1-100 gate).
"""

LINE = "I hit snooze on myself. We overslept together \u2014 that's teamwork."


def check() -> None:
    """Assert the entry is a single valid line inside the 1-100 char gate."""
    assert LINE, "entry must not be empty"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 100, f"entry must be 1-100 chars, got {len(LINE)}"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
