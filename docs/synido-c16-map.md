# Synido TempoPAD C16 — show MIDI map

For the MVP live stack. Keep the C16 on **USB** (not BLE) during shows. Put the device in **CUSTOM mode** (MODE button green). Use **PAD BANK** A–D for pads and **CTRL BANK** A for knobs/faders/buttons unless noted.

Full weekend steps: [mvp-weekend-guide.md](./mvp-weekend-guide.md). Approach context: [live-performance-system-approach.md](./live-performance-system-approach.md).

---

## Hardware orientation

```
        [ OLED ]     [ Play | Stop | Record ]

 K1 K2 K3 K4 K5 K6 K7 K8
 F1      F2      F3      F4
 M S R   M S R   M S R   M S R     ← 12 assignable buttons (4 columns)

 PAD13  PAD14  PAD15  PAD16
 PAD9   PAD10  PAD11  PAD12
 PAD5   PAD6   PAD7   PAD8
 PAD1   PAD2   PAD3   PAD4         ← bottom row (closest to you)
```

Factory CUSTOM pad notes, MIDI channel **1**:

| PAD BANK | Notes (PAD1→PAD16) | Bank light |
| --- | --- | --- |
| **A** | 36–51 | Red |
| **B** | 52–67 | Green |
| **C** | 68–83 | Blue |
| **D** | 84–99 | Yellow |

Factory transport CCs (ch 1): Play **97**, Stop **98**, Record **99**.

Factory CTRL BANK A (verify with MIDI learn): knobs often **CC1–8**, faders **CC33–36**, buttons **CC49–60** (col1 M/S/R = 49/50/51 …).

---

## Ableton MIDI prefs (once)

1. USB-C cable → Mac. Power C16 on.
2. Live → Settings → Link, Tempo & MIDI.
3. Input **Synido TempoPAD C16**: Track **On**, Remote **On**. Sync Off.
4. Output: Remote **On** if you want pad feedback later (optional for MVP).
5. Do **not** rely on BLE for the show.

---

## Transport

| Control | Factory MIDI | Map in Live |
| --- | --- | --- |
| Play | CC97 ch1 | Transport Play |
| Stop | CC98 ch1 | Transport Stop |
| Record | CC99 ch1 | Leave unmapped live (or Session Record if you want) |

How: Cmd+M → click Play → press C16 Play → click Stop → press Stop → Cmd+M.

---

## PAD BANK A — SAFE (never AI-written)

Select **PAD BANK A** (red).

| Pad | Note | Live / M4L mapping |
| --- | --- | --- |
| PAD1 | 36 | Fire SAFE scene **1** (Session scene index 0) |
| PAD2 | 37 | SAFE scene **2** |
| PAD3 | 38 | SAFE scene **3** |
| PAD4 | 39 | SAFE scene **4** |
| PAD5 | 40 | SAFE scene **5** |
| PAD6 | 41 | SAFE scene **6** |
| PAD7 | 42 | SAFE scene **7** |
| PAD8 | 43 | SAFE scene **8** |
| PAD9 | 44 | SAFE home: stop non-SAFE clips + fire scene 1 |
| PAD10 | 45 | Next SAFE scene (optional; or leave unmapped) |
| PAD11 | 46 | Prev SAFE scene (optional) |
| PAD12 | 47 | **Panic**: Stop All Clips + fire SAFE scene 1 |
| PAD13–16 | 48–51 | Reserved |

Scene launch: Cmd+M → click scene launch triangle → hit pad. Color SAFE scenes red/orange in Live.

---

## PAD BANK B — Palette + dice / commit / skip

Select **PAD BANK B** (green).

| Pad | Note | Mapping |
| --- | --- | --- |
| PAD1 | 52 | Palette scene **9** (Session scene index 8) |
| PAD2 | 53 | Palette scene **10** |
| PAD3 | 54 | Palette scene **11** |
| PAD4 | 55 | Palette scene **12** |
| PAD5 | 56 | Palette scene **13** |
| PAD6 | 57 | Palette scene **14** |
| PAD7 | 58 | Palette scene **15** |
| PAD8 | 59 | Palette scene **16** |
| PAD9 | 60 | **Dice** → M4L / show brain |
| PAD10 | 61 | **Commit** → fire suggested palette scene |
| PAD11 | 62 | **Skip** → clear suggestion |
| PAD12 | 63 | Undo last AI commit (optional) |
| PAD13–16 | 64–67 | Optional one-shots / stem mute hits |

If M4L brain is not built yet: Dice = glance at rule card; Commit = manually launch the chosen palette scene with PAD1–8.

---

## PAD BANK C — Live play / band

Select **PAD BANK C** (blue). Notes **68–83**.

| Profile | Mapping |
| --- | --- |
| **band** | MIDI track Drum Rack or instrument (Track On for this port) |
| **club / av** | Leave empty, or 16 one-shots on a dedicated track |

Do not map these pads as Remote scene launches when using them as instruments (Track vs Remote conflict). Prefer Track for BANK C; Remote for A/B/D.

---

## PAD BANK D — TD looks

Select **PAD BANK D** (yellow).

| Pad | Note | Mapping |
| --- | --- | --- |
| PAD1 | 84 | TD look 1 (club default) |
| PAD2 | 85 | TD look 2 (av default) |
| PAD3 | 86 | TD look 3 (band default) |
| PAD4–8 | 87–91 | Extra looks |
| PAD9 | 92 | TD blackout |
| PAD10 | 93 | TD next look |
| PAD11 | 94 | TD hold / freeze |
| PAD12 | 95 | Reserved |
| PAD13–16 | 96–99 | Optional profile cues (prefer checklist switch for MVP) |

Route via Max → OSC to TD, or MIDI In CHOP in TD listening to C16. See `internal/mvp/td/tdableton-onebox.md`.

---

## CTRL BANK A — knobs, faders, buttons

Select **CTRL BANK A**.

### Knobs K1–K8 (learn actual CC in Live)

| Knob | Intended map |
| --- | --- |
| K1–K4 | Audio Effect Rack macros 1–4 on “Show FX” track |
| K5 | Stem group Drums level |
| K6 | Stem group Music/Other level |
| K7 | TDA Rack macro → TD intensity |
| K8 | Master Dry/Wet or Cue gain |

### Faders F1–F4 (factory CC33–36)

| Fader | Intended map |
| --- | --- |
| F1 | Track 1 (kick/drums) volume |
| F2 | Track 2 (bass) volume |
| F3 | Track 3 (music/vox) volume |
| F4 | Return A (FX) or master trim |

### Assignable buttons (factory CC49–60 on BANK A)

| Column | M | S | R |
| --- | --- | --- | --- |
| Col1 (CC49–51) | **AI MUTE** latch → M4L | AI arm (optional) | — |
| Col2 (CC52–54) | Launch quantize 1/2 | Quantize 1 bar | — |
| Col3 (CC55–57) | TD blackout | TD next look | — |
| Col4 (CC58–60) | Metronome | — | — |

**AI MUTE:** Map CC49 (or learned CC) to a Max `[toggle]` that gates Dice/Commit. When muted, SAFE pads still work.

---

## Mapping checklist (Ableton)

1. Cmd+M (MIDI Map Mode).
2. Map transport Play/Stop.
3. PAD BANK A: scenes 1–8 + Panic (PAD12). Prefer mapping Panic to a M4L “panic” bang if Stop All + scene 1 needs two actions.
4. PAD BANK B: scenes 9–16; then Dice/Commit/Skip into M4L (or skip M4L until Sunday).
5. Exit MIDI Map Mode. Save Set as `ShowTemplate.als`.
6. File → Save Live Set as Default Set (optional) once the map is stable.

---

## Muscle-memory summary

| Want | Do |
| --- | --- |
| Safe show | PAD BANK A → pads 1–8 |
| Kill AI weirdness | Col1 **M** (AI MUTE) then PAD A |
| Panic | PAD BANK A → PAD12 |
| Try something new | PAD BANK B → PAD9 Dice → PAD10 Commit |
| Visuals | PAD BANK D → PAD1–3 |
| Band hands | PAD BANK C |
