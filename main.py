"""Bitcoin closing-price call for 7 December 2026 (Binance BTC/USDT).

Design: a deterministic, offline writer. The entry text was fixed at build
time from live market research (see BUILD-REPORT.md): after the 4 December
capitulation flush to $42,000 (a record $3.76B of liquidations, daily RSI
12.24), the oversold bounce targets the 4 December close of $45,358 but
stalls just under it while December spot-ETF outflows of $839.8M cap the
bounce, so the call is $45,214.

The program takes no input, makes no network call and uses no clock or
randomness, so every run writes byte-identical output. It writes only to
MAKEFUN_OUTPUT_DIR (falling back to /output, the grader's mount) and
validates the text against the gate (UTF-8, 1-240 characters, not only
whitespace) before writing.
"""

import os
import sys

ENTRY_TEXT = (
    "$45,214. After the Dec 4 flush to $42,000 liquidated $3.76B and left "
    "daily RSI at 12.24, the oversold bounce lifts BTC back toward the "
    "Dec 4 close of $45,358 but stalls just under it as Dec spot-ETF "
    "outflows of $839.8M cap the bounce."
)

MAX_CHARS = 240


def output_dir() -> str:
    """Output directory: the grader's mount, or /output as fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-240 chars, not only whitespace."""
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")


def main() -> int:
    validate(ENTRY_TEXT)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
