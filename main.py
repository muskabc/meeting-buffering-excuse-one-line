"""Emit one excuse for nodding off mid-meeting."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I wasn't asleep \u2014 I was buffering; this meeting's been "
    "loading since slide two, so my brain installed an update and restarted."
)


def target_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("excuse must fit the one-line limit")
    destination = target_path()
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
