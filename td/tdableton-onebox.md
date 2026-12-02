# TDAbleton one-box setup (MVP)

Ableton + TouchDesigner on the **same Mac**. No second machine, no Link dependency for visuals.

Official docs: [TDAbleton](https://docs.derivative.ca/TDAbleton).

## Install (once)

1. Quit Ableton Live.
2. Open TouchDesigner → Palette → **TDAbleton → Live 11+** → drag `tdAbletonPackage` into a project.
3. On Utilities page: choose your Live version → **Install**.
4. Open Live → Settings → Link, Tempo & MIDI → Control Surface slot → **TouchDesigner** (Input/Output None).
5. Reload the Live Set. From TD, add **TDA Master** to Live’s Master track when prompted (or use Add TDA Master on `abletonSong`).

Requirements: Live **11.1.5+**, TD **2021.20k+**.

## MVP visual graph

Keep it cheap on GPU:

1. `abletonSong` (from package) — playing/tempo/cue.
2. Optional `abletonTrack` on Drums track — level → TOP brightness.
3. Three Container COMPs or Switch TOP: **look_club**, **look_av**, **look_band** (solid color + noise + level is enough).
4. MIDI In CHOP (device: Synido TempoPAD C16) **or** OSC In:
   - Note 84 → select look 0 (club)
   - Note 85 → look 1 (av)
   - Note 86 → look 2 (band)
   - Note 92 → blackout (multiply by 0)

Prefer reading Live scene index via TDAbleton and mapping scenes 1–8 to subtle SAFE looks if MIDI In is busy.

## Audio safety rule

- TD is **not** in the audio path.
- Ableton → audio interface exclusively.
- Mid-show test: Cmd+Q TD (or force quit) while a SAFE scene plays — audio must continue.

## Performance caps (one box)

- Prefer 1280×720 or projector native; avoid 4K gen.
- No cloud generative models during the set.
- If frames drop: disable feedback TOPs first, not Ableton buffer size.

## Save

Save as `~/Music/LiveShow/TD/ShowVisuals.toe` and open it in the show-open card after Ableton.

## Checklist

Use `docs/td-look-checklist.md` before show.
