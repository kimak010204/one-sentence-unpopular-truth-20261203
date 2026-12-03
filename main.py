"""One Sentence, One Unpopular Truth.

Prints the entry line to stdout and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline).
Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

ENTRY = "Everyone says they hate drama, yet the group chat with the drama is the only one nobody mutes."


def validate(text: str) -> None:
    """Gate: 1-200 chars, no surrounding whitespace, exactly one sentence."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
