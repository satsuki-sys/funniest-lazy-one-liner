#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one original joke about being lazy to /output/entry.txt.

The line is a single sentence, well under the 200-character cap, in the
voice of someone proudly lazy: getting your life together, redefined as
never having to leave the couch.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

JOKE = (
    "I finally got my life together: "
    "everything I need is within arm's reach of the couch."
)


def build_line() -> str:
    """Return the one-liner, exactly as it will be judged."""
    return JOKE


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
