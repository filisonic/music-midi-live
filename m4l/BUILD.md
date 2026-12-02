# Max for Live — Show Brain (MVP build recipe)

No `.amxd` binary ships from this store (Max devices are binary / machine-built). Build this audio-effect device once in Max for Live and save to your User Library as `ShowBrain_MVP.amxd`.

## What it does

- **AI MUTE** gate (**CC49** — see `c16_midi.py` / `docs/synido-c16-map.md`).
- **Dice** (note **60**) → picks next palette scene index from a table (never 0–7 SAFE).
- **Commit** (note **61**) → `call fire` on that Session scene (indices **8–15** = Live scenes 9–16).
- **Skip** (note **62**) → clears pending suggestion.
- **Panic** (note **47**) → stop all clips + fire SAFE scene 0.

SAFE pads 1–8 (notes 36–43) should stay as **direct Ableton MIDI mappings**. Panic can be Ableton-mapped or wired here.

Constants: `m4l/c16_midi.py` (Python) and the top of `showbrain.js` must stay aligned with `docs/synido-c16-map.md`.

## Create the device

1. Ableton → empty MIDI or audio track → drag **Max Audio Effect** (blank) or Max MIDI Effect.
2. Open editor (top-right Max button).
3. Build patch below (or paste JS into `js` object).
4. File → Save As → `ShowBrain_MVP.amxd` in User Library.
5. Drop on a track named `Show Brain` in `ShowTemplate.als`.

## Patch outline (objects)

```
[midiin]  (or use device MIDI inlet — prefer Ableton MIDI Map into [ctlin] / [notein])
   |
[notein] ---- notes 60/61/62/47  (Dice/Commit/Skip/Panic if not using CC)
[ctlin 49] -- AI MUTE → [toggle] → gate

Dice bang → [js showbrain.js] or table lookup → set pending scene index (8..15)
Commit bang → if mute==0 → [live.path live_set scenes $1] → [live.object] → call fire
Skip → pending = -1
Panic → live_set call stop_all_clips ; then fire scenes 0
```

Live API scene fire (0-based). Example message chain for scene 9 (palette 1):

```
[live.path live_set scenes 8]
|
[live.object]
|
[call fire]
```

Stop all clips:

```
[live.path live_set]
|
[live.object]
|
[call stop_all_clips]
```

Docs: [Live API](https://docs.cycling74.com/userguide/m4l/live_api/).

## `showbrain.js` (drop next to device or in `js` path)

Copy `showbrain.js` from this folder into the device directory, then `[js showbrain.js]`.

Messages from Max:

- `mute 0|1`
- `dice` — compute suggestion
- `commit` — fire pending
- `skip` — clear
- `panic` — stop + SAFE 1
- `profile club|av|band` — optional (changes table)
- `settable 8 9 10 11 12 13 14 15` — palette scene indices

## Ableton MIDI Map into the device

1. Put `ShowBrain_MVP` on a track.
2. Cmd+M → click Dice parameter (or Map button you expose) → hit C16 PAD BANK B PAD9.
3. Same for Commit, Skip, AI MUTE, Panic.

Expose parameters with `[live.dial]` / `[live.toggle]` / `[live.button]` so Remote mapping sticks in the Set.

## MVP without finishing Max

Use `dice-rules.md` + manual PAD B scene launches. Still counts as Dice→Commit for weekend pass.
