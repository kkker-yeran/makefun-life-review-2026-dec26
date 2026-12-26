#!/usr/bin/env python3
import argparse
from pathlib import Path

TEXT = "Two stars: billed as my 2026 comeback, but the lead's big arc was checking spam at 2 a.m. in case destiny had landed in the junk folder."


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()

    assert TEXT.isascii(), "TEXT must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "TEXT must be a single line"
    assert len(TEXT) <= 160, "TEXT must be at most 160 characters"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
