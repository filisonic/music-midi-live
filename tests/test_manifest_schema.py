from __future__ import annotations

import csv
from pathlib import Path

import pytest

from tools.dice.engine import DiceError, load_manifest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "library" / "manifest.csv"
REQUIRED = {
    "id",
    "path",
    "source",
    "bpm",
    "key",
    "energy",
    "tags",
    "scenarios",
    "role",
    "stem_group",
    "scene_slot",
}


def test_header_columns():
    with MANIFEST.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        assert REQUIRED.issubset(set(reader.fieldnames or []))


def test_mvp_counts_per_profile():
    rows = load_manifest(MANIFEST)
    for profile in ("club", "av", "band"):
        safes = [
            r
            for r in rows
            if r.role == "safe" and (profile in r.scenarios or "*" in r.scenarios)
        ]
        pals = [
            r
            for r in rows
            if r.role == "palette" and (profile in r.scenarios or "*" in r.scenarios)
        ]
        assert len(safes) >= 8, profile
        assert len(pals) >= 8, profile


def test_missing_file_errors():
    with pytest.raises(DiceError):
        load_manifest(ROOT / "library" / "nope.csv")
