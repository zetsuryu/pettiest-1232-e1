#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — entry #1.

Writes one line (1-140 chars) to /output/entry.txt.
Chosen from 8 candidates: clipboard angle — concrete detail (boarding pass,
Wi-Fi password from 2019) + twist (stale clipboard paste instead of the
fresh copy). Ranked #1 by the builder, confirmed by independent reviser
re-rank and by the TokenRouter second judge (DeepSeek, no new lines written
by the judge). Gate asserted before writing: 1-140 chars, single line,
not whitespace-only.
"""
import os

LINE = (
    "I copied my boarding pass, opened the airline app, and my clipboard "
    "helpfully pasted the Wi-Fi password from 2019 instead."
)


def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
