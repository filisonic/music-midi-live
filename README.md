<<<<<<< HEAD
# music-midi-live
=======
# music-midi-live

Live performance stack for Ableton Live + Max for Live + TouchDesigner + Synido TempoPAD C16.

Unique sets via scenario profiles (`club` / `av` / `band`), a mandatory SAFE bank, and an AI dice layer that never sits on the audio clock.

## Status

MVP weekend pack + hardened **dice CLI** (offline, no cloud LLM). Ableton/Max device binaries are built on your Mac from recipes in `m4l/`.

## Quick start (no Ableton)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
dice suggest --csv library/manifest.csv --profile club --key 8A --energy 6 --bpm 124
dice demo --csv library/manifest.csv --profile club
pytest -q
```

## Layout

| Path | Purpose |
| --- | --- |
| `docs/` | Architecture, weekend guide, C16 map, show-open |
| `library/` | Folder layout + `manifest.csv` |
| `profiles/` | club / av / band notes |
| `m4l/` | ShowBrain Max recipe + JS + C16 MIDI constants |
| `td/` | One-box TDAbleton notes |
| `tools/dice/` | Dice engine CLI |
| `tests/` | Unit tests |

## Show night

1. Follow `docs/mvp-weekend-guide.md`
2. C16 map: `docs/synido-c16-map.md`
3. Show-open card: `docs/show-open-card.md`

## Constraints

- One machine · USB C16 · SAFE always reachable · AI MUTE kills dice/commit
- No Lexicon required for MVP · no cloud LLM on stage
>>>>>>> main
