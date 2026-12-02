from __future__ import annotations

import json
from pathlib import Path

import pytest

from tools.dice.cli import main

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "library" / "manifest.csv"


def test_cli_suggest_json(capsys):
    with pytest.raises(SystemExit) as ei:
        main(
            [
                "suggest",
                "--csv",
                str(MANIFEST),
                "--profile",
                "club",
                "--key",
                "8A",
                "--energy",
                "6",
                "--bpm",
                "124",
                "--json",
            ]
        )
    assert ei.value.code == 0
    data = json.loads(capsys.readouterr().out)
    assert isinstance(data, list) and data
    assert data[0]["role"] == "palette"
    assert not str(data[0]["scene_slot"]).startswith("safe")


def test_cli_mute_blocks(capsys):
    with pytest.raises(SystemExit) as ei:
        main(
            [
                "suggest",
                "--csv",
                str(MANIFEST),
                "--profile",
                "club",
                "--mute",
            ]
        )
    assert ei.value.code == 2
    assert "muted" in capsys.readouterr().err.lower()


def test_cli_validate_ok():
    with pytest.raises(SystemExit) as ei:
        main(["validate", "--csv", str(MANIFEST)])
    assert ei.value.code == 0


def test_cli_demo_ok(capsys):
    with pytest.raises(SystemExit) as ei:
        main(
            [
                "demo",
                "--csv",
                str(MANIFEST),
                "--profile",
                "band",
                "--key",
                "1A",
                "--energy",
                "4",
                "--bpm",
                "120",
                "--steps",
                "2",
            ]
        )
    assert ei.value.code == 0
    out = capsys.readouterr().out
    assert "demo dry-run OK" in out
