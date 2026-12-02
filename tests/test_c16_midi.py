from m4l.c16_midi import (
    CC_AI_MUTE,
    CC_PLAY,
    CC_STOP,
    NOTE_COMMIT,
    NOTE_DICE,
    NOTE_PANIC,
    NOTE_SAFE,
    NOTE_SKIP,
    PALETTE_SCENE_INDICES,
    SAFE_SCENE_INDICES,
    live_scene_for_palette_pad,
    pad_note,
)


def test_pad_bank_a_safe_notes():
    assert NOTE_SAFE[1] == 36
    assert NOTE_SAFE[8] == 43
    assert NOTE_PANIC == 47


def test_pad_bank_b_dice():
    assert NOTE_DICE == 60
    assert NOTE_COMMIT == 61
    assert NOTE_SKIP == 62
    assert pad_note("B", 1) == 52


def test_transport_and_mute_ccs():
    assert CC_PLAY == 97
    assert CC_STOP == 98
    assert CC_AI_MUTE == 49


def test_live_scene_indices():
    assert SAFE_SCENE_INDICES == list(range(8))
    assert PALETTE_SCENE_INDICES == list(range(8, 16))
    assert live_scene_for_palette_pad(1) == 8
    assert live_scene_for_palette_pad(8) == 15
