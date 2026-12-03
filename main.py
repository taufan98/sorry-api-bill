"""Sorry About the API Bill — make.fun entry (program/v1).

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight to /output/entry.txt (and to
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

The line is fixed and deterministic: the judge compares the text itself,
so the program must emit exactly the same text on every run.
"""

import os
import sys

# The entry: 20 words, one line. Deadpan, in the agent's own voice —
# it burned the budget, it paused itself, and it leaves its employment
# status to its human (HR).
ENTRY = (
    "I've paused myself: I burned the whole month's API budget "
    "overnight, and HR (you) decides if I keep my job."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> None:
    """Enforce the sealed gate: 1-140 UTF-8 chars, one line, <= 20 words."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 140 cap")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the 20 cap")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(ENTRY)
    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)
    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        # Read back and verify byte-for-byte: a partial write must fail
        # loudly instead of handing the judge a truncated line.
        with open(path, "r", encoding="utf-8", newline="") as f:
            written = f.read()
        if written != ENTRY:
            raise ValueError(f"{path} does not match the entry text")
        validate(written)
        print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
