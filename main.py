#!/usr/bin/env python3
"""One word for my Wi-Fi speed right now.

Writes the entry text to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

ENTRY_TEXT = "Molasses. My Wi-Fi pours slower than January treacle."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    # Self-validation: re-read and check every spec constraint.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY_TEXT, "output bytes differ from entry text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 180, f"total chars {len(text)} outside 1-180"

    word, _, note = text.partition(". ")
    assert word, "missing the one word"
    assert " " not in word, "the word must be a single word"
    note_words = note.split()
    assert len(note_words) <= 8, f"note has {len(note_words)} words, max 8"
    assert len(note) <= 100, f"note has {len(note)} chars, max 100"

    print(text)
    print("chars:", len(text))
    print("word:", word)
    print("note words:", len(note_words), "note chars:", len(note))
    print("OK: entry valid")


if __name__ == "__main__":
    main()
