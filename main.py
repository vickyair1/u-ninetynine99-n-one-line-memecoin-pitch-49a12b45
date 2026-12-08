"""One-Line Memecoin Pitch entry (program/v1).

Writes the entry's single pitch line to /output/entry.txt.
The line pitches an invented memecoin, $EMU, in one sentence:
the bird that beat an army in 1932, with a flightless supply
and a demand that is anything but.

Revision note: the pitch leans on the real 1932 Emu War, where
the Australian military withdrew against the birds; the slogan
half ("supply is flightless, demand is not") carries the pitch
on its own, and at 88 characters the line stays short enough
to hold the smaller-text tie-break against equal rivals.
"""

import os

LINE = (
    "$EMU: backed by the bird that beat an army in 1932; "
    "supply is flightless, demand is not."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
