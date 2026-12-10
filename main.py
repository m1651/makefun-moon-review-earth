#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt (falling back to ./output/entry.txt if /output is not
writable). Stdlib only, no network, deterministic output.
"""

import os

LINE = (
    "I pulled your tides for four billion years, and you repaid me with "
    "deadlines and telescopes aimed at my face."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    assert "http" not in LINE and "://" not in LINE, "line must have no links"
    assert LINE.isascii(), "line must be plain ASCII English"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write to /output/entry.txt or ./output/entry.txt")


if __name__ == "__main__":
    main()
