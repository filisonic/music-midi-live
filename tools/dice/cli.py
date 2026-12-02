"""CLI entry: `dice suggest` / `dice demo` / `dice validate`."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .engine import (
    DiceEngine,
    DiceError,
    load_manifest,
    palette_scene_index,
    suggest,
)


def _cmd_suggest(args: argparse.Namespace) -> int:
    try:
        rows = load_manifest(args.csv)
        eng = DiceEngine(
            rows,
            profile=args.profile,
            muted=args.mute,
            bpm_tol=args.bpm_tol,
            energy_tol=args.energy_tol,
            seed=args.seed,
        )
        if args.list:
            cands = eng.candidates(key=args.key, energy=args.energy, bpm=args.bpm)
            _print_tracks(cands, as_json=args.json)
            return 0
        track = eng.suggest(
            key=args.key,
            energy=args.energy,
            bpm=args.bpm,
            walk=not args.random,
        )
        _print_tracks([track], as_json=args.json)
        if args.commit:
            committed = eng.commit()
            idx = palette_scene_index(committed.scene_slot)
            print(
                f"# commit scene_slot={committed.scene_slot} live_scene_index={idx}",
                file=sys.stderr,
            )
        return 0
    except DiceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def _cmd_demo(args: argparse.Namespace) -> int:
    """Dry-run a short show without Ableton."""
    try:
        rows = load_manifest(args.csv)
        eng = DiceEngine(
            rows,
            profile=args.profile,
            muted=True,
            bpm_tol=args.bpm_tol,
            energy_tol=args.energy_tol,
            seed=args.seed,
        )
        print(f"profile={args.profile} AI_MUTE=on (SAFE only mode)")
        safes = [
            r
            for r in rows
            if r.is_safe and (args.profile in r.scenarios or "*" in r.scenarios)
        ]
        print(f"SAFE scenes available: {len(safes)}")
        for s in safes[:8]:
            print(f"  SAFE  {s.scene_slot:7}  {s.id}")

        print("\nAI_MUTE=off — dice walk:")
        eng.set_mute(False)
        key, energy, bpm = args.key, args.energy, args.bpm
        for i in range(args.steps):
            try:
                t = eng.suggest(key=key, energy=energy, bpm=bpm)
                eng.commit()
                idx = palette_scene_index(t.scene_slot)
                print(
                    f"  step {i+1}: dice→commit {t.scene_slot} "
                    f"(Live scene {idx + 1 if idx is not None else '?'}) "
                    f"key={t.key} energy={t.energy} bpm={t.bpm} id={t.id}"
                )
                key, energy, bpm = t.key, t.energy, t.bpm
            except DiceError as exc:
                print(f"  step {i+1}: blocked/empty — {exc}")
                break

        print("\nAI_MUTE=on — dice must fail:")
        eng.set_mute(True)
        try:
            eng.suggest(key=key, energy=energy, bpm=bpm)
            print("  ERROR: dice succeeded while muted")
            return 1
        except DiceError as exc:
            print(f"  ok: {exc}")
        print("\ndemo dry-run OK")
        return 0
    except DiceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def _cmd_validate(args: argparse.Namespace) -> int:
    try:
        rows = load_manifest(args.csv)
    except DiceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    errors: list[str] = []
    for profile in ("club", "av", "band"):
        safes = [
            r
            for r in rows
            if r.is_safe and (profile in r.scenarios or "*" in r.scenarios)
        ]
        pals = [
            r
            for r in rows
            if r.role == "palette" and (profile in r.scenarios or "*" in r.scenarios)
        ]
        if len(safes) < 8:
            errors.append(f"{profile}: need ≥8 SAFE, have {len(safes)}")
        if len(pals) < 8:
            errors.append(f"{profile}: need ≥8 palette, have {len(pals)}")
        for r in pals:
            if r.is_safe:
                errors.append(f"{r.id}: palette row marked SAFE")
    if errors:
        for e in errors:
            print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"OK: {len(rows)} rows; profiles club/av/band have ≥8 SAFE + ≥8 palette")
    return 0


def _print_tracks(tracks, *, as_json: bool) -> None:
    if as_json:
        payload = [
            {
                "id": t.id,
                "path": t.path,
                "bpm": t.bpm,
                "key": t.key,
                "energy": t.energy,
                "scene_slot": t.scene_slot,
                "live_scene_index": palette_scene_index(t.scene_slot),
                "role": t.role,
            }
            for t in tracks
        ]
        print(json.dumps(payload, indent=2))
        return
    for t in tracks:
        idx = palette_scene_index(t.scene_slot)
        print(
            f"{t.scene_slot:7}  {t.id:20}  bpm={t.bpm:<6} key={t.key:<4} "
            f"energy={t.energy}  live_idx={idx}  {t.path}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dice", description="Live show dice engine (offline)")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--csv", type=Path, default=Path("library/manifest.csv"))
        sp.add_argument("--profile", choices=["club", "av", "band"], default="club")
        sp.add_argument("--key", default="8A")
        sp.add_argument("--energy", type=int, default=6)
        sp.add_argument("--bpm", type=float, default=124.0)
        sp.add_argument("--bpm-tol", type=float, default=2.0)
        sp.add_argument("--energy-tol", type=int, default=2)
        sp.add_argument("--seed", type=int, default=None)

    s = sub.add_parser("suggest", help="Suggest palette clip(s)")
    add_common(s)
    s.add_argument("--mute", action="store_true", help="AI MUTE on (blocks dice)")
    s.add_argument("--list", action="store_true", help="Print full ranked list")
    s.add_argument("--random", action="store_true", help="Random among candidates")
    s.add_argument("--commit", action="store_true", help="Commit after suggest")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=_cmd_suggest)

    d = sub.add_parser("demo", help="Dry-run SAFE + dice without Ableton")
    add_common(d)
    d.add_argument("--steps", type=int, default=3)
    d.set_defaults(func=_cmd_demo)

    v = sub.add_parser("validate", help="Validate manifest schema + MVP counts")
    v.add_argument("--csv", type=Path, default=Path("library/manifest.csv"))
    v.set_defaults(func=_cmd_validate)

    return p


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    raise SystemExit(args.func(args))


if __name__ == "__main__":
    main()
