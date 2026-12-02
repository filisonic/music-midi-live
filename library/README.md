# Library starter (MVP)

Copy this folder to `~/Music/LiveShow/Library/` on the show Mac.

## Layout

```
Library/
  own/stems/      ← your separated stems (Live 12 Separate Stems output or exports)
  own/clips/      ← your loops / edits / productions
  collected/      ← purchased / collected full tracks or loops
  manifest.csv    ← source of truth for tags + scene slots
```

No Lexicon required. Streaming files do not belong here for live use.

## manifest.csv

Columns:

`id,path,source,bpm,key,energy,tags,scenarios,role,stem_group,scene_slot`

- `path` — relative to `Library/` or absolute on your Mac (update placeholders).
- `source` — `own` or `collected`.
- `scenarios` — `club`, `av`, `band`, or `*` (usable in all). Use one scenario per row; duplicate rows to list the same file in multiple scenarios.
- `role` — `safe` (scenes 1–8), `palette` (scenes 9–16), `ai` (optional side material).
- `scene_slot` — `safe-1`…`safe-8` or `pal-1`…`pal-8`.
- `energy` — 1–10.
- `key` — Camelot (`8A`) or classical (`Am`); be consistent within a profile.

## Minimum for weekend pass

Per profile (`club`, `av`, `band`):

- 8 rows with `role=safe`
- 8 rows with `role=palette`

Placeholder paths in the example CSV point at fictional filenames under `own/clips` and `collected`. Replace with real files; keep `id` / `scene_slot` stable once you map C16.

## Ableton load order

1. Filter CSV for tonight’s `scenarios` + `role=safe`.
2. Warp and drop into Session scenes 1–8 in `scene_slot` order.
3. Same for `role=palette` → scenes 9–16.
4. Do not let AI overwrite SAFE slots.
