#!/usr/bin/env python3
"""Entry for make.fun 'One Line to Your Boss You'd Never Send'.

Writes one line to entry.txt (gate: UTF-8, 1-200 chars).
"""
import os

ENTRY = (
    "Sir, your 2am 'quick question' ping had a 9am answer, and my "
    "resignation letter has lived in drafts since final_v7_REAL."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 200 characters."""
    assert text.strip() and len(text) <= 200, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
