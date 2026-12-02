# Project context — live performance music system

Durable decisions and stack facts for this Project. Detail and options live in [live-performance-system-approach.md](./live-performance-system-approach.md).

## Goal

Pull music from a central local library, then use AI so each live performance is uniquely generated/augmented — not a replay of the same set — while a rehearsed safe set remains reachable every night.

## Owned tools

- Ableton Live
- Max/MSP (incl. Max for Live)
- TouchDesigner
- iPad apps (incl. AUM)
- Synido TempoPAD **C16**

## Locked decisions (2026-12-02)

| Decision | Choice |
| --- | --- |
| Show format | **All three**, scenario-based per day: DJ/club · AV install · band+electronics |
| Library | **Both** own stems/productions **and** a large collected library |
| Machines | **One machine** (Ableton + Max + TD + control on the same box) |
| Safe fallback | **Mandatory** every night — AI muteable mid-show |
| Controller | Synido TempoPAD **C16** — pad-accurate MIDI map required |

## Architecture defaults

- **Core stack:** Ableton-centric Session View + Max for Live show brain + TDAbleton visuals + C16 (+ iPad chooser).
- **Profiles:** `club` / `av` / `band` swap clip banks, C16 map layers, TD scenes, and AI policy; share one template Set and one library of record.
- **Library of record (MVP):** folders + CSV/SQLite (own stems + collected). Lexicon later when scale hurts. Streaming = discovery only.
- **AI doctrine:** offline prep + live dice/overlays; never on the master clock; always bypassable.
- **One-box rule:** USB C16; no multi-box Link dependency for MVP; TD fails soft (audio continues).

## Current phase

**MVP build in progress** — weekend execute pack ready.

- Guide: [mvp-weekend-guide.md](./mvp-weekend-guide.md)
- C16 map: [synido-c16-map.md](./synido-c16-map.md)
- Starters: `../internal/mvp/`

No Lexicon, no cloud LLM, no second machine for this phase.
