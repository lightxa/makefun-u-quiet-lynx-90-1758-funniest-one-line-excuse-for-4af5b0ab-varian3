"""Funniest one-line excuse for being late (variant 3).

Pure stdlib, deterministic, no network. Writes one line to
/output/entry.txt.
"""

import os

ENTRY = (
    "Sorry I'm late: I got ready in 10 minutes, then spent 30 deciding "
    "whether I looked like someone who got ready in 10 minutes."
)


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1 to 200 characters, one line."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1 to 200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
