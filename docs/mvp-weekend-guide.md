# MVP weekend guide — execute on your Mac

Hands-on Fri → Sat → Sun checklist for the locked live stack. No Lexicon, no cloud LLM, one machine.

| Doc | Role |
| --- | --- |
| This guide | Step-by-step |
| [synido-c16-map.md](./synido-c16-map.md) | Pad-accurate C16 map |
| [ableton-set-recipe.md](./ableton-set-recipe.md) | Ableton Session template recipe |
| [project-context.md](./project-context.md) | Locked decisions |
| [../internal/mvp/](../internal/mvp/) | Copyable starters (CSV, profiles, M4L recipe, TD notes) |

---

## Offline dice CLI (optional, no Ableton)

From a checkout of `filisonic/music-midi-live` (or the local agent scaffold):

```bash
pip install -e ".[dev]"
dice validate --csv library/manifest.csv
dice demo --csv library/manifest.csv --profile club
dice suggest --csv library/manifest.csv --profile club --key 8A --energy 6 --bpm 124 --list
```

Never suggests SAFE rows; `--mute` / AI MUTE blocks dice and commit.

## Goal for the weekend

Prove:

1. Three scenario profiles (`club` / `av` / `band`) on one Ableton template.
2. **SAFE** scenes always reachable with **AI MUTE** on.
3. At least one **Dice → Commit** path that changes a non-SAFE scene.
4. TDAbleton on the same box; quitting TD does not stop audio.
5. Synido C16 USB drives SAFE / panic / transport without the mouse.

---

## Exact folder layout

On your Mac, create a show root (example path — change username as needed):

```
~/Music/LiveShow/
  Library/
    own/
      stems/
      clips/
    collected/
    manifest.csv          ← copy from Project store, then edit paths
  Sets/
    ShowTemplate.als      ← you create in Ableton
  TD/
    ShowVisuals.toe       ← you create / save
  Profiles/               ← optional local copies of profile notes
  ShowOpenCard.md         ← copy text from § Show-open card below
```

Starter artifacts to copy from the Project store:

```
/cursor/stores/self/internal/mvp/library/   →  ~/Music/LiveShow/Library/
/cursor/stores/self/internal/mvp/profiles/  →  ~/Music/LiveShow/Profiles/
/cursor/stores/self/internal/mvp/m4l/       →  keep open as recipe (build in Max)
/cursor/stores/self/internal/mvp/td/        →  TD setup notes
```

If you cannot see the Cursor store path on the Mac, download/export those files from the Project / chat attachments into `~/Music/LiveShow/`.

### manifest.csv columns

```csv
id,path,source,bpm,key,energy,tags,scenarios,role,stem_group,scene_slot
```

| Column | Values |
| --- | --- |
| `source` | `own` \| `collected` |
| `scenarios` | `club` \| `av` \| `band` \| `*` (all) — comma-ok in quotes |
| `role` | `safe` \| `palette` \| `ai` |
| `energy` | integer 1–10 |
| `key` | e.g. `8A`, `Am`, `F#m` |
| `scene_slot` | `safe-1`…`safe-8` or `pal-1`…`pal-8` |

Example file: `internal/mvp/library/manifest.csv` (placeholder paths — replace with real files).

---

## Ableton scene numbering

One Session View template:

| Scenes | Name prefix | Color | C16 |
| --- | --- | --- | --- |
| **1–8** | `SAFE 1` … `SAFE 8` | Red/orange | PAD BANK A pads 1–8 |
| **9–16** | `PAL 1` … `PAL 8` | Green/blue | PAD BANK B pads 1–8 |

Suggested tracks (minimal):

1. Drums / kick  
2. Bass  
3. Music / other  
4. Vox / texture  
5. MIDI instrument (band)  
6. Show FX (Audio Effect Rack — macros for K1–K4)  
7. M4L Show Brain (audio effect on a return or empty audio track)  
Master: TDA Master device for TDAbleton  

Profile swap for MVP = **swap clip contents** in those scene slots (or Save As `ShowTemplate_club.als` etc. if faster). Same MIDI map either way.

---

## Fri night (~1–2 h) — prep

- [ ] Create `~/Music/LiveShow/` tree as above.
- [ ] Copy `manifest.csv` + `library/README.md` from `internal/mvp/library/`.
- [ ] Drop **real** audio into `own/clips`, `own/stems`, `collected` (even 24 short loops is enough).
- [ ] Edit `manifest.csv`: ≥**8 safe + 8 palette** rows tagged for **each** of `club`, `av`, `band` (reuse files with different `scenarios`/`role` if needed — 24 unique files is ideal, fewer OK if tagged for multiple scenarios).
- [ ] Open Ableton → new Set → Session View → create **16 scenes** named as above → Save as `Sets/ShowTemplate.als`.
- [ ] Confirm Max for Live works (drop any M4L device).
- [ ] Install/confirm [TDAbleton](https://docs.derivative.ca/TDAbleton): close Live → in TD Palette `TDAbleton > Live 11+` install package → open Live → Control Surface = TouchDesigner → add **TDA Master** to Master track.
- [ ] Print or pin [synido-c16-map.md](./synido-c16-map.md).
- [ ] Charge C16; pack USB-A→C cable.

---

## Saturday — SAFE banks + C16

### Morning / afternoon — load SAFE audio

- [ ] Filter `manifest.csv` for `role=safe` + `scenarios` includes `club`.
- [ ] Warp each file in Live (warp markers correct, clip launch: Trigger, quantize 1 bar).
- [ ] Place club SAFE material into scenes **1–8** (one coherent “safe set” — boring is fine).
- [ ] Color scenes 1–8 red; rename `SAFE 1`…`SAFE 8`.
- [ ] Repeat for **av** and **band** SAFE:
  - **Fast path:** Save As `ShowTemplate_av.als` / `ShowTemplate_band.als` and replace SAFE clips only.
  - **One-Set path:** keep a written list of which clips belong to which profile and swap before soundcheck.

### C16 mapping

Follow [synido-c16-map.md](./synido-c16-map.md) exactly:

- [ ] USB only; CUSTOM mode; CTRL BANK A; Live Remote+Track On.
- [ ] Map Play CC97 / Stop CC98.
- [ ] PAD BANK A: pads 1–8 → scenes 1–8.
- [ ] PAD BANK A PAD12 → Panic (Stop All Clips + scene 1 — use M4L panic if needed; see `internal/mvp/m4l/`).
- [ ] Map Col1 **M** button → AI MUTE toggle on M4L (or a dummy `[toggle]` you will wire Sunday).
- [ ] Save Set.

### Rehearse (AI muted)

- [ ] AI MUTE on.
- [ ] Run SAFE 1→8 for club without mouse.
- [ ] Hit Panic mid-run — must return to SAFE 1 silence/home.
- [ ] Load av SAFE set/profile — repeat.
- [ ] Load band SAFE — repeat (PAD BANK C can stay unmapped until Sunday).

**Saturday done when:** three SAFE runs work, Panic works, no mouse for SAFE/transport.

---

## Sunday — palette, dice, TD, profile drill

### Palette

- [ ] For **club** and at least **one** other profile: fill scenes **9–16** from `role=palette` rows.
- [ ] Map PAD BANK B pads 1–8 → scenes 9–16.
- [ ] Color palette scenes green.

### Dice / Commit / Skip (minimal AI)

Pick one path:

**A — Rules card (zero Max coding)**  
- [ ] Print `internal/mvp/m4l/dice-rules.md`.  
- [ ] PAD9 Dice = look at last played key/energy → pick next palette scene from card.  
- [ ] PAD10 Commit = fire that scene on PAD B.  
- [ ] PAD11 Skip = ignore.

**B — M4L stub (recommended if comfortable)**  
- [ ] Build device from `internal/mvp/m4l/BUILD.md` (Live API fire + AI MUTE gate).  
- [ ] Map PAD B notes 60/61/62 → Dice / Commit / Skip.  
- [ ] Optional: run `internal/mvp/m4l/dice_suggest.py` offline to precompute suggestion order into the device’s table.

- [ ] With AI MUTE **off**, Dice→Commit must change playback vs SAFE-only.  
- [ ] With AI MUTE **on**, Dice/Commit do nothing; SAFE still works.

### TouchDesigner (one box)

- [ ] Follow `internal/mvp/td/tdableton-onebox.md`.
- [ ] One simple look per profile (even solid color + audio-reactive level is enough).
- [ ] Bind PAD BANK D pads 1–3 → look select (MIDI In or OSC).
- [ ] Play SAFE with TD open; **quit TD** mid-play — Ableton audio must continue.

### Profile switch drill (&lt;5 min each)

- [ ] club → av → band using your Save-As sets or clip-swap checklist.
- [ ] Each time: SAFE soundcheck → optional arm AI → one Dice/Commit.
- [ ] Fill **Show-open card** (below) and keep it on the desk.

---

## Show-open card (copy to `~/Music/LiveShow/ShowOpenCard.md`)

```
SHOW OPEN — one box
1. Audio interface on; speakers/phones safe level
2. C16 USB cable in; power on; CUSTOM mode; PAD BANK A; CTRL BANK A
3. Open Ableton Set for tonight’s profile (club / av / band)
4. Open TD project; confirm TDAbleton connected (no red error)
5. AI MUTE ON
6. SAFE soundcheck: scenes 1–8 via C16; test Panic (PAD12)
7. Optional: arm AI (MUTE off); test Dice→Commit once
8. Go

PANIC: PAD BANK A → PAD12
AI OFF: CTRL BANK A → column1 M button
SAFE: PAD BANK A pads 1–8
```

---

## Done criteria (MVP pass)

| # | Criterion | Pass? |
| --- | --- | --- |
| 1 | Three profiles selectable (sets or swap) | |
| 2 | SAFE playable with AI muted on each | |
| 3 | Dice→Commit changes a non-SAFE scene | |
| 4 | Panic returns to SAFE home | |
| 5 | TD quit does not stop audio | |
| 6 | No Lexicon / no cloud / no second computer | |

When all six pass, Phase 1 MVP is complete. Next: harden library (Phase 2) only if tagging/search hurts.

---

## Blockers that need you (hardware / files)

These cannot be finished in the cloud agent:

- Real audio files for `Library/`
- Ableton Live Set saved on your Mac
- Physical C16 USB mapping verification (learn CCs if factory differs)
- Max for Live device binary (`.amxd`) if you build from the recipe
- TD `.toe` with your looks

If any Fri step fails (no TDAbleton install rights, Live version &lt; 11.1.5, etc.), stop and note the error — do not invent a second machine workaround for MVP.
