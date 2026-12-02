# Profile: band

Band + electronics — click/cues, beds, live pads.

## Clip bank intent

- **SAFE 1–8:** Click/cues, arrangement beds, rehearsed song sections. Tempo locked to set list (example 120).
- **PAL 9–16:** Alternate beds, FX, fills — only what the band rehearsed as optional layers.

Filter `manifest.csv`: `scenarios=band`.

## AI policy

| Setting | Value |
| --- | --- |
| Aggressiveness | Very low |
| Dice rules | Same key/BPM only; prefer `own` |
| Auto-fire | Never |
| MIDI co-pilot | Side lanes only (Phase 3); off for MVP |
| AI MUTE default | ON for most of the set |

## TD look notes

- Subtle reactive; do not distract from performers.
- Default look → PAD BANK D **PAD3** (note 86).

## C16 emphasis

PAD A SAFE/cues · **PAD BANK C** Drum Rack / instrument (Track MIDI) · Panic reachable · Dice optional.

## Switch-in checklist

1. Open `ShowTemplate_band.als`.
2. Enable Track input for C16 on the instrument track; Remote still on for SAFE pads.
3. TD look PAD3.
4. SAFE/click check with band; AI MUTE ON unless testing palette layers.
