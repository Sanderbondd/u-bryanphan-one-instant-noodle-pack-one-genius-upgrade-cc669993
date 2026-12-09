"""Entry for "One Instant Noodle Pack, One Genius Upgrade"
(make.fun bounty u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

Writes one sentence (146 characters) describing the single best real-world
upgrade for a packet of instant noodles to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable is
unset. Python 3, standard library only, no network, no input files.
"""

import os
import sys
from pathlib import Path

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
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
