"""Copy the sales-line entry to the output directory, validating the gate."""

import os
import sys
from pathlib import Path


def main() -> int:
    base = Path(__file__).parent
    source = base / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    # Strip only trailing line endings; the program adds exactly one newline.
    text = text.rstrip("\r\n")
    if "\n" in text or "\r" in text or "\x00" in text:
        print("error: entry must be a single line without NUL bytes", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 199):
        print(f"error: entry length {len(text)} outside 1-199 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
