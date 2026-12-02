# Ableton Set recipe (MVP template)

Build `ShowTemplate.als` once, then Save As per profile (`ShowTemplate_club.als`, `_av`, `_band`) or swap clip rows.

## Session layout

| Scenes | Name | Color | C16 |
| --- | --- | --- | --- |
| 1–8 | `SAFE 1`…`SAFE 8` | Red/orange | PAD BANK A 1–8 |
| 9–16 | `PAL 1`…`PAL 8` | Green | PAD BANK B 1–8 |

## Tracks (minimal)

1. **Drums** — kick / drum loops  
2. **Bass**  
3. **Music** — harmonic / other  
4. **Texture / Vox**  
5. **Band MIDI** — Drum Rack or instrument (PAD BANK C → Track In)  
6. **Show FX** — Audio Effect Rack; macros 1–4 → C16 K1–K4  
7. **Show Brain** — empty audio track + `ShowBrain_MVP.amxd` (see `m4l/BUILD.md`)  
**Master** — TDA Master (TDAbleton)

## Clip settings (SAFE + palette)

- Warp on; launch **Trigger**; quantize **1 Bar** (AV may use 2 Bars / None for drones)
- Follow Action: Off for MVP
- Clip names match `manifest.csv` `id` when practical

## MIDI prefs

- Synido TempoPAD C16: **Track On**, **Remote On**, Sync Off  
- USB only for shows  
- Map per `docs/synido-c16-map.md`

## Profile switch (MVP)

1. Open the profile Set (or swap SAFE 1–8 + PAL 9–16 from that profile’s CSV rows)  
2. Set tempo island (club ~124, band click tempo, av free/slow)  
3. AI MUTE ON → SAFE soundcheck → optional arm AI  

## Pre-flight

- [ ] Panic (PAD A 12) returns to SAFE 1  
- [ ] AI MUTE blocks Dice/Commit  
- [ ] TD quit does not stop audio  
