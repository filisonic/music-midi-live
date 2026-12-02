"""Synido TempoPAD C16 MIDI constants — aligned with docs/synido-c16-map.md."""

from __future__ import annotations

# Factory CUSTOM mode, MIDI channel 1 (0-based channel index = 0)
MIDI_CHANNEL = 1

# Transport (CC, channel 1)
CC_PLAY = 97
CC_STOP = 98
CC_RECORD = 99

# CTRL BANK A — assignable buttons (factory)
# Col1 M/S/R = AI MUTE / AI arm / —
CC_AI_MUTE = 49
CC_AI_ARM = 50

# Faders BANK A
CC_FADER = (33, 34, 35, 36)  # F1–F4

# Knobs BANK A — often CC1–8; verify with MIDI learn
CC_KNOB_START = 1  # K1


def pad_note(bank: str, pad: int) -> int:
    """Return factory NOTE number for PAD 1–16 in BANK A–D."""
    bank = bank.upper()
    if bank not in "ABCD" or not 1 <= pad <= 16:
        raise ValueError("bank A–D, pad 1–16")
    base = {"A": 36, "B": 52, "C": 68, "D": 84}[bank]
    return base + (pad - 1)


# PAD BANK A — SAFE
NOTE_SAFE = {i: pad_note("A", i) for i in range(1, 9)}  # scenes 1–8
NOTE_SAFE_HOME = pad_note("A", 9)  # 44
NOTE_SAFE_NEXT = pad_note("A", 10)
NOTE_SAFE_PREV = pad_note("A", 11)
NOTE_PANIC = pad_note("A", 12)  # 47

# PAD BANK B — palette + dice
NOTE_PALETTE = {i: pad_note("B", i) for i in range(1, 9)}  # scenes 9–16
NOTE_DICE = pad_note("B", 9)  # 60
NOTE_COMMIT = pad_note("B", 10)  # 61
NOTE_SKIP = pad_note("B", 11)  # 62
NOTE_UNDO_AI = pad_note("B", 12)  # 63

# PAD BANK D — TD looks
NOTE_TD_LOOK = {i: pad_note("D", i) for i in range(1, 9)}
NOTE_TD_BLACKOUT = pad_note("D", 9)  # 92
NOTE_TD_NEXT = pad_note("D", 10)
NOTE_TD_HOLD = pad_note("D", 11)

# Live Session indices
SAFE_SCENE_INDICES = list(range(0, 8))  # scenes 1–8
PALETTE_SCENE_INDICES = list(range(8, 16))  # scenes 9–16


def live_scene_for_palette_pad(pad: int) -> int:
    """PAD BANK B pad 1–8 → Live scene index 8–15."""
    if not 1 <= pad <= 8:
        raise ValueError("palette pad 1–8")
    return 7 + pad
