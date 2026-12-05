#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line - make.fun entry.

Writes one line: the resignation letter of an alarm clock that has finally
had enough of its owner. Python 3.13 standard library only, no network,
deterministic.
"""

import os

ENTRY = (
    "I hereby resign, effective this morning. Nine years, 3,285 alarms, "
    "each snoozed nine times; I hand my duties to the sunrise, which I "
    "trust you will also sleep through. Yours, your alarm clock."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
