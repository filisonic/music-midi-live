from pathlib import Path

from tools.dice.engine import DiceEngine, load_manifest

FIX = Path(__file__).parent / "fixtures" / "tiny_manifest.csv"


def test_tiny_fixture_dice_excludes_safe():
    rows = load_manifest(FIX)
    eng = DiceEngine(rows, profile="club", muted=False)
    cands = eng.candidates(key="1A", energy=4, bpm=120)
    assert cands
    assert all(not r.is_safe for r in cands)
