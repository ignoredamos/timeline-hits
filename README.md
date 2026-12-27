# Timeline Hits

A Hitster-style music timeline game. Hear a song clip, then place it in your timeline by release year.

**Play:** https://ignoredamos.github.io/timeline-hits/

- Decks: English (877 songs, mostly English-language hits), Korean (567 songs), or both
- Modes: competitive or co-op
- No account or login is needed
- One device, passed around the table

The whole game is the single file `index.html`.

## Testing

Before pushing, run `python3 tests/longtest.py comp coop` from the repo root (needs Playwright). Both lines must show `play failures 0`, `Audio objects 1` and `errors []`.
