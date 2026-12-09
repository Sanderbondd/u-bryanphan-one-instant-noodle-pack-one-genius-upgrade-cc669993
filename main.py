"""Entry for "One Instant Noodle Pack, One Genius Upgrade"
(make.fun bounty u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Writes one sentence (146 characters) describing the single best real-world
upgrade for a packet of instant noodles to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable is
unset. After writing, it reads the file back and verifies the bytes match
the intended line exactly, failing loudly on any mismatch. Python 3,
standard library only, no network, no input files.
"""

import os
import sys
from pathlib import Path

# The entry line: exactly 146 characters, one line, as submitted.
# Do not change it — the post-write verification below checks the
# written file byte-for-byte against this constant.
ENTRY = (
    "Stir a spoonful of peanut butter into the steaming broth until it melts "
    "into a silky, nutty, satay-rich soup that tastes like a $15 bowl of ramen."
)

MAX_CHARS = 180


def main() -> int:
    if "--help" in sys.argv:
        print("Usage: python3 main.py [--help]")
        print(
            "Writes the one-line noodle upgrade to "
            "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
        )
        return 0

    # The gate: entry.txt must be UTF-8 text of 1-180 characters, not only
    # white space, and the brief asks for a single line. Fail loudly
    # instead of silently writing an entry that cannot pass.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"error: entry line must be 1-{MAX_CHARS} characters, "
            f"got {len(ENTRY)}",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry line must not be only white space", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    # Post-write verification: read the file back and assert byte-for-byte
    # equality with the intended line. A silent write failure (disk error,
    # partial write, encoding surprise) must fail loudly here instead of
    # producing an entry that cannot pass.
    written = out_path.read_bytes()
    expected = ENTRY.encode("utf-8")
    if written != expected:
        print(
            "error: verification failed: entry.txt does not match the "
            f"intended line byte-for-byte (wrote {len(written)} bytes, "
            f"expected {len(expected)} bytes)",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
