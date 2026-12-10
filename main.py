"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes a single funny line about a phone dying at 1% battery
to /output/entry.txt. Python 3.13 standard library only.
"""

import hashlib
from pathlib import Path

JOKE = "My phone died at 1% mid-text, so my mum now thinks 'I love y' was my dying wish."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = JOKE
    # Gate checks (mirror the sealed scorer): 1-140 characters,
    # single line, no leading/trailing whitespace, UTF-8 text.
    assert 1 <= len(line) <= 140, f"length {len(line)} out of range 1-140"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have leading or trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")

    # Read back and verify byte-for-byte what was written.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line + "\n", "read-back mismatch"
    assert written.strip() == line, "read-back content mismatch"

    print(line)
    print(f"chars={len(line)} bytes={len(written.encode('utf-8'))} "
          f"sha256={hashlib.sha256(written.encode('utf-8')).hexdigest()}")


if __name__ == "__main__":
    main()
