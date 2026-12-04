#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "SOL Tomorrow: The Sharpest Call Wins": a concrete
$67 landing in a tight $65-$69 range, grounded in the reclaimed $62.35
washout and the three straight lower closes that cap bounces at $70,
with a checkable invalidation (a close below $62.35). Chosen over a
bearish $63 continuation call (ignores the full washout reclaim) and a
bullish $71 reclaim call (fights the lower-highs sequence with no
catalyst). Deterministic: a fixed text, no network, no randomness.
"""
import os
from pathlib import Path

LINE = "SOL lands at $67 tomorrow, holding a $65-$69 range as the month-long selloff exhausts itself: today's $62.35 washout was fully reclaimed, but three straight lower closes ($72.49, $70.55, $68.76) cap every bounce at $70. A close below $62.35 kills this call."
TEXT = LINE + "\n"
MAX_CHARS = 300


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "$67" not in body or "$62.35" not in body:
        raise ValueError("entry must keep its forecast and invalidation levels")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
