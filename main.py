#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry."""

from pathlib import Path

ENTRY = (
    "I entered 2026 vowing to save money and learn Spanish; "
    "by December my empty wallet had taught me one fluent phrase: "
    "'no hay dinero.'"
)


def main() -> None:
    # Wallet's fluent phrase still has to fit the one-line stage: 1..200 chars.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
