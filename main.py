#!/usr/bin/env python3
"""One Emoji for the Market Today -- make.fun entry.

The pick: a single sleepy face, U+1F634.

Why this glyph, for this day: today is Sunday 6 December 2026, so the
market is literally asleep -- the US exchanges are closed for the weekend.
And it is sleeping off a bruising Friday: the S&P 500 fell 1.47% and the
Nasdaq 2.37% in a tech-led sell-off (Nvidia down 7.8%) after a shock jobs
report showed payrolls shrinking, wiping out the entire week's gains in
one session. The week went nowhere, the market went face-down, and now
there is nothing to do but sleep it off until Monday's open.

One glyph, no words, no trailing newline: exactly the emoji, and nothing
else, written to /output/entry.txt.
"""

from pathlib import Path

# U+1F634 SLEEPY FACE -- the market, lights out for the weekend.
EMOJI = "\U0001F634"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EMOJI, encoding="utf-8")

    # Guard the gate: read the file back and fail loudly unless it is
    # exactly one character, U+1F634, with no trailing newline or extras.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != EMOJI or len(written) != 1:
        raise SystemExit(
            f"entry.txt failed verification: expected exactly U+1F634, "
            f"got {written!r} ({len(written)} chars)"
        )


if __name__ == "__main__":
    main()
