#!/usr/bin/env python3
"""Offline dice helper — no cloud, no Ableton required.

Reads manifest.csv, prints a suggested palette order for a profile
given the last played key/energy/bpm.

Usage:
  python3 dice_suggest.py --csv ../library/manifest.csv --profile club \\
      --key 8A --energy 6 --bpm 124
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def camelot_neighbors(key: str) -> set[str]:
    k = key.strip().upper()
    # Accept simple Camelot like 8A / 8B; also pass-through classical keys as exact-only
    if len(k) >= 2 and k[-1] in "AB" and k[:-1].isdigit():
        n = int(k[:-1])
        mode = k[-1]
        other = "B" if mode == "A" else "A"
        return {f"{n}{mode}", f"{(n % 12) + 1}{mode}", f"{((n - 2) % 12) + 1}{mode}", f"{n}{other}"}
    return {key.strip()}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--csv", type=Path, required=True)
    p.add_argument("--profile", required=True, choices=["club", "av", "band"])
    p.add_argument("--key", required=True)
    p.add_argument("--energy", type=int, required=True)
    p.add_argument("--bpm", type=float, required=True)
    args = p.parse_args()

    rows = list(csv.DictReader(args.csv.open(newline="", encoding="utf-8")))
    cand = []
    for r in rows:
        scenarios = {s.strip() for s in r["scenarios"].split(",")}
        if args.profile not in scenarios and "*" not in scenarios:
            continue
        if r["role"] != "palette":
            continue
        cand.append(r)

    keys = camelot_neighbors(args.key)

    def score(r: dict) -> tuple:
        bpm = float(r["bpm"])
        energy = int(r["energy"])
        key_ok = 0 if r["key"].strip().upper() in {k.upper() for k in keys} else 1
        return (key_ok, abs(bpm - args.bpm), abs(energy - args.energy), r["scene_slot"])

    cand.sort(key=score)
    print(f"profile={args.profile} from key={args.key} energy={args.energy} bpm={args.bpm}")
    print("suggested palette order (best first):")
    for r in cand:
        print(
            f"  {r['scene_slot']:7}  {r['id']:16}  bpm={r['bpm']} key={r['key']} "
            f"energy={r['energy']}  {r['path']}"
        )


if __name__ == "__main__":
    main()
