"""ETH tomorrow price call: one direction, one target, one invalidation.

Writes the entry text to entry.txt in the make.fun output directory.
The call commits to a close, a catalyst tied to today's Fed decision,
and an exact price that proves it wrong — no hedging allowed.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "ETH closes tomorrow at $1,512, up: today's Fed hold with a dovish "
    "dot plot squeezes shorts who sold the 15% slide to $1,407, and the "
    "$1,467 24h high breaks by 2pm ET. I'm wrong below $1,398 — that is "
    "the stop, no wiggle room."
)
MAX_CHARS = 240


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "$1,512" not in ENTRY or "$1,398" not in ENTRY:
        print("entry must name an exact target and invalidation", file=sys.stderr)
        return 1
    sentences = ENTRY.count(". ")
    if sentences > 1:
        print("entry must stay within two sentences", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
