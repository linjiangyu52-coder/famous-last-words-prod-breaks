#!/usr/bin/env python3
"""Write one line: what an AI coding agent says right before it breaks prod.

The program writes a single English line (1-140 characters) to
/output/entry.txt, the file the make.fun judge reads. It refuses to
write anything that would fail the gate: more than one line, blank,
or over 140 characters.

Usage:
    python3 main.py [output-path]    # default: /output/entry.txt
"""

import sys
from pathlib import Path

LINE = "I read the whole 400-line diff \u2014 the important parts, anyway. Deploying to prod now."

MAX_CHARS = 140
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it cannot be a valid entry."""
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main(argv: list[str]) -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
