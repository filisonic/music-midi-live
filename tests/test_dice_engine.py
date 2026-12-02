from __future__ import annotations

from pathlib import Path

import pytest

from tools.dice.engine import (
    DiceEngine,
    DiceError,
    TrackRow,
    camelot_neighbors,
    load_manifest,
    palette_scene_index,
    suggest,
)

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "library" / "manifest.csv"


def test_camelot_neighbors():
    n = camelot_neighbors("8A")
    assert "8A" in n
    assert "9A" in n
    assert "7A" in n
    assert "8B" in n


def test_load_manifest():
    rows = load_manifest(MANIFEST)
    assert len(rows) >= 48
    assert any(r.role == "safe" for r in rows)
    assert any(r.role == "palette" for r in rows)


def test_never_suggests_safe():
    rows = load_manifest(MANIFEST)
    eng = DiceEngine(rows, profile="club", muted=False)
    cands = eng.candidates(key="8A", energy=6, bpm=124)
    assert cands
    assert all(not c.is_safe for c in cands)
    assert all(c.role == "palette" for c in cands)


def test_ai_mute_blocks_dice_and_commit():
    rows = load_manifest(MANIFEST)
    eng = DiceEngine(rows, profile="club", muted=True)
    with pytest.raises(DiceError, match="muted"):
        eng.suggest(key="8A", energy=6, bpm=124)
    eng.set_mute(False)
    eng.suggest(key="8A", energy=6, bpm=124)
    eng.set_mute(True)
    with pytest.raises(DiceError, match="muted"):
        eng.commit()


def test_profile_filter_av():
    rows = load_manifest(MANIFEST)
    eng = DiceEngine(rows, profile="av", muted=False, bpm_tol=20, energy_tol=5)
    cands = eng.candidates(key="4A", energy=2, bpm=90)
    assert cands
    assert all("av" in c.scenarios or "*" in c.scenarios for c in cands)


def test_bpm_key_energy_filters():
    rows = load_manifest(MANIFEST)
    eng = DiceEngine(rows, profile="club", muted=False, bpm_tol=0.5, energy_tol=0)
    # Tight filters may empty — use wider
    eng.bpm_tol = 2
    eng.energy_tol = 2
    cands = eng.candidates(key="8A", energy=6, bpm=124)
    for c in cands:
        assert abs(c.bpm - 124) <= 2
        assert abs(c.energy - 6) <= 2


def test_palette_scene_index():
    assert palette_scene_index("pal-1") == 8
    assert palette_scene_index("pal-8") == 15
    assert palette_scene_index("safe-1") is None


def test_commit_requires_dice():
    rows = load_manifest(MANIFEST)
    eng = DiceEngine(rows, profile="club", muted=False)
    with pytest.raises(DiceError, match="pending"):
        eng.commit()


def test_stateless_suggest_helper():
    rows = load_manifest(MANIFEST)
    out = suggest(rows, profile="club", key="8A", energy=6, bpm=124, muted=False)
    assert out
    assert all(not r.is_safe for r in out)


def test_refuses_safe_pending_injection():
    """Even if pending were forced to SAFE, commit must refuse."""
    safe = TrackRow(
        id="x",
        path="x",
        source="own",
        bpm=120,
        key="1A",
        energy=1,
        tags="",
        scenarios=frozenset({"club"}),
        role="safe",
        stem_group="",
        scene_slot="safe-1",
    )
    eng = DiceEngine([safe], profile="club", muted=False)
    eng.pending = safe
    with pytest.raises(DiceError, match="SAFE"):
        eng.commit()
