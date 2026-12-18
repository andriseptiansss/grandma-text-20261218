#!/usr/bin/env python3
"""Writes grandma's text to /output/entry.txt (MAKEFUN_OUTPUT_DIR locally)."""
import os
import pathlib

LINE = "darling i told the bridge club you're a doctor now, wear the white shirt sunday and don't correct anyone xx"


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate wants 1-120"
    assert "\n" not in LINE, "one line means one line"
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
