# Timeline Hits

A Hitster-style music timeline game for phones. Hear a 30-second clip, then place the song in your timeline by release year.

**Play:** https://ignoredamos.github.io/timeline-hits/

- Decks: English (877 songs, mostly English-language hits), Korean (567 songs), or both
- Modes: competitive (with optional Hitster tokens) or co-op (5 lives)
- Clips and album art come from Apple's public iTunes Search API, so no account or login is needed
- One phone, passed around the table

The whole game is the single file `index.html`.

## Testing

Before pushing, run `python3 tests/longtest.py comp coop` from the repo root (needs Playwright). Both lines must show `play failures 0`, `Audio objects 1` and `errors []`.
