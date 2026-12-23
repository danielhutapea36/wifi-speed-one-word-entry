# One Word for Your Wi-Fi Speed Right Now

**Entry text:** `Molasses. My Wi-Fi pours slower than January treacle.`

- Total: 53 characters (limit 180)
- The word: **Molasses** (one word)
- The note: "My Wi-Fi pours slower than January treacle." — 7 words (limit 8), 43 characters (limit 100)

## Why this word

With 982 submissions, generic speed words ("fast", "slow", "glacial",
"snail", "turtle", "dial-up", "buffering") are almost certainly taken many
times over. "Molasses" is a distinctive, vivid image — thick, sticky, slow —
and the note lands the joke fast with a second specific image (syrup pouring
in January cold) instead of restating the word.

## How it works

`main.py` (stdlib only, no network, deterministic) writes the exact entry
text to `/output/entry.txt`, then re-reads it and self-validates: UTF-8,
1–180 characters total, note at most 8 words and at most 100 characters,
then prints the text and the counts.

## Verification

- Ran `main.py` twice; both runs produced byte-identical `/output/entry.txt`
  (sha256 `2f1dbc299f39efa1fb70d4ad589c4058ab886566a22d1ea7baa42e3a3dcd3db8`).
- `python3 -m py_compile main.py` — clean.
- Kit local check: see report (transcripts checks fail/skip as expected —
  the coordinator bundles transcripts at submission time).
