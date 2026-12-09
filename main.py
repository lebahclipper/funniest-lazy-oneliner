#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt.
No network, no dependencies, deterministic output.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def build_line() -> str:
    """Compose the entry line: one joke about being lazy."""
    task = "'get off the couch'"
    return (
        f"I put {task} on my to-do list, "
        "crossed it off, and took a nap to celebrate."
    )


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 UTF-8 chars, one line, not blank."""
    line = text.strip()
    if not line:
        raise SystemExit("gate failed: entry is empty or whitespace only")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"gate failed: entry is {len(line)} chars, max {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: entry must be a single line")
    return line


def main() -> None:
    line = validate(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
