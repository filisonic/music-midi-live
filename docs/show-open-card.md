# Show-open card

Print or keep on the desk.

```
SHOW OPEN — one box
1. Audio interface on; speakers/phones safe level
2. C16 USB cable in; power on; CUSTOM mode; PAD BANK A; CTRL BANK A
3. Open Ableton Set for tonight’s profile (club / av / band)
4. Open TD project; confirm TDAbleton connected (no red error)
5. AI MUTE ON (CTRL BANK A → column1 M / CC49)
6. SAFE soundcheck: scenes 1–8 via C16; test Panic (PAD BANK A → PAD12)
7. Optional: arm AI (MUTE off); test Dice→Commit once (PAD BANK B PAD9→PAD10)
8. Go

PANIC:   PAD BANK A → PAD12
AI OFF:  CTRL BANK A → column1 M (CC49)
SAFE:    PAD BANK A pads 1–8
PALETTE: PAD BANK B pads 1–8
DICE:    PAD BANK B PAD9 / COMMIT PAD10 / SKIP PAD11
TD:      PAD BANK D PAD1 club · PAD2 av · PAD3 band
```

Offline prep (optional):

```bash
dice validate --csv library/manifest.csv
dice demo --csv library/manifest.csv --profile club
dice suggest --csv library/manifest.csv --profile club --key 8A --energy 6 --bpm 124 --list
```
