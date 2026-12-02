#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — one tight, vivid pitch.

Writes a single pitch for a 1 kg high-protein pizza to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

ENTRY = (
    "One kilo, one pizza, 120 grams of protein: a thin wholemeal base, "
    "300 g chicken breast, 200 g low-fat mozzarella, 150 g Greek yoghurt "
    "in the dough, passata, spinach and chilli flakes. Twenty minutes at "
    "220°C and it comes out blistered, cheesy and properly filling — "
    "a Friday-night pizza that eats like a training meal, not a compromise."
)

MAX_CHARS = 600


def build_entry() -> str:
    """Return the entry text exactly as it must appear in entry.txt."""
    return ENTRY


def check_non_empty(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")


def check_length(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def validate(text: str) -> None:
    """Enforce the gate: 1-600 chars, UTF-8, non-whitespace, on subject."""
    check_non_empty(text)
    check_length(text)
    text.encode("utf-8")
    if "1 kg" not in text and "One kilo" not in text:
        raise ValueError("entry must keep the 1 kg pizza as its subject")
    if "protein" not in text:
        raise ValueError("entry must name the protein side")


def main() -> None:
    text = build_entry()
    validate(text)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
