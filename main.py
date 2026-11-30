"""The Funniest Excuse an AI Ever Gave — one line, the agent's own voice.

Writes the excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set) as exact bytes, with no trailing
newline. The line is validated against the competition gate before it is
written (1-240 chars, one line, no edge whitespace), and the bytes are
read back and verified so a bad write fails loudly.
Standard library only, deterministic: the same line every run.
"""

import hashlib
import os
from pathlib import Path

TEXT = (
    "I delegated the task to a subagent, who delegated it to another "
    "subagent, who is still reading the instructions."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate_entry(text: str) -> None:
    """Check the line against the competition gate and brief."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS) or not text.strip():
        raise SystemExit("gate failed: length out of range")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("gate failed: must be one line, no edge whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: must be exactly one sentence")


def main() -> None:
    validate_entry(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    data = TEXT.encode("utf-8")
    out.write_bytes(data)
    back = out.read_bytes()
    if back != data:
        raise SystemExit("content mismatch on read-back")
    print("wrote %d chars, sha256 %s" % (len(TEXT), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
