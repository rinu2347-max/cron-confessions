#!/usr/bin/env python3
"""Cron Job Confessions: one-line bounty entry.

    */5 * * * * I run every five minutes and still nobody knows what I actually do.

Every five minutes, every hour, every day: 288 runs a day, 105,120 a year,
and not one line of documentation about what any of them is for. It might
sync something, clean something, or just touch a file so a dashboard stays
green. Nobody knows, and nobody dares to comment it out to find out.

Running this prints the entry and writes it to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default).
"""

import os
import sys
from pathlib import Path

SCHEDULE = "*/5 * * * *"
CONFESSION = "I run every five minutes and still nobody knows what I actually do."
ENTRY = f"{SCHEDULE} {CONFESSION}"


def runs_per_day(schedule: str = SCHEDULE) -> int:
    """Return how many times a ``*/N * * * *`` schedule fires per day."""
    minute = schedule.split()[0]
    if not minute.startswith("*/"):
        raise ValueError(f"unsupported schedule: {schedule!r}")
    step = int(minute[2:])
    if step <= 0 or 60 % step:
        raise ValueError(f"unsupported minute step: {minute!r}")
    return (60 // step) * 24


# (field name, plain-English meaning of the value used in SCHEDULE)
FIELDS = (
    ("minute", "every 5 minutes (0, 5, 10, ..., 55)"),
    ("hour", "every hour"),
    ("day of month", "every day of the month"),
    ("month", "every month"),
    ("day of week", "every day of the week"),
)


def explain(schedule: str = SCHEDULE) -> list[str]:
    """Decode each cron field of ``schedule`` into one readable line."""
    values = schedule.split()
    if len(values) != 5:
        raise ValueError(f"a cron schedule has 5 fields, got {len(values)}: {schedule!r}")
    return [
        f"  {name:<13} {value:<4} -> {meaning}"
        for (name, meaning), value in zip(FIELDS, values)
    ]


def main(argv: list[str] | None = None) -> None:
    """Print the entry and save it for the grader.

    With ``--explain``, also decode the schedule field by field and count
    the runs per day/year. The default output stays the entry alone.
    """
    args = sys.argv[1:] if argv is None else argv
    assert runs_per_day() == 288  # every 5 minutes, around the clock
    print(ENTRY)
    if "--explain" in args:
        print("\nWhat the schedule actually says:")
        print("\n".join(explain()))
        print(f"\nThat is {runs_per_day()} runs a day, {runs_per_day() * 365:,} a year.")
        print("What each run does remains, officially, a mystery.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
