"""Offline dice engine: suggest palette clips; never SAFE; respects AI mute."""

from __future__ import annotations

import csv
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


PROFILES = frozenset({"club", "av", "band"})
ROLES = frozenset({"safe", "palette", "ai"})


class DiceError(ValueError):
    """Invalid input or empty candidate set."""


@dataclass(frozen=True)
class TrackRow:
    id: str
    path: str
    source: str
    bpm: float
    key: str
    energy: int
    tags: str
    scenarios: frozenset[str]
    role: str
    stem_group: str
    scene_slot: str

    @property
    def is_safe(self) -> bool:
        return self.role == "safe" or self.scene_slot.startswith("safe-")


def camelot_neighbors(key: str) -> set[str]:
    """Return key + ±1 Camelot wheel steps and relative major/minor."""
    k = key.strip().upper()
    if len(k) >= 2 and k[-1] in "AB" and k[:-1].isdigit():
        n = int(k[:-1])
        if not 1 <= n <= 12:
            return {key.strip()}
        mode = k[-1]
        other = "B" if mode == "A" else "A"
        return {
            f"{n}{mode}",
            f"{(n % 12) + 1}{mode}",
            f"{((n - 2) % 12) + 1}{mode}",
            f"{n}{other}",
        }
    return {key.strip()}


def parse_scenarios(raw: str) -> frozenset[str]:
    parts = {p.strip() for p in raw.split(",") if p.strip()}
    return frozenset(parts)


def load_manifest(path: Path | str) -> list[TrackRow]:
    p = Path(path)
    if not p.is_file():
        raise DiceError(f"manifest not found: {p}")
    rows: list[TrackRow] = []
    with p.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {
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
        if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
            missing = required - set(reader.fieldnames or [])
            raise DiceError(f"manifest missing columns: {sorted(missing)}")
        for i, r in enumerate(reader, start=2):
            role = (r.get("role") or "").strip()
            if role and role not in ROLES:
                raise DiceError(f"line {i}: invalid role {role!r}")
            try:
                bpm = float(r["bpm"])
                energy = int(r["energy"])
            except (TypeError, ValueError) as exc:
                raise DiceError(f"line {i}: bad bpm/energy") from exc
            rows.append(
                TrackRow(
                    id=r["id"].strip(),
                    path=r["path"].strip(),
                    source=r["source"].strip(),
                    bpm=bpm,
                    key=r["key"].strip(),
                    energy=energy,
                    tags=r.get("tags") or "",
                    scenarios=parse_scenarios(r.get("scenarios") or ""),
                    role=role,
                    stem_group=(r.get("stem_group") or "").strip(),
                    scene_slot=(r.get("scene_slot") or "").strip(),
                )
            )
    return rows


def _profile_match(row: TrackRow, profile: str) -> bool:
    return profile in row.scenarios or "*" in row.scenarios


def _score(
    row: TrackRow,
    *,
    key: str,
    energy: int,
    bpm: float,
    bpm_tol: float,
    energy_tol: int,
) -> tuple[int, float, int, str] | None:
    if abs(row.bpm - bpm) > bpm_tol:
        return None
    if abs(row.energy - energy) > energy_tol:
        return None
    keys = {k.upper() for k in camelot_neighbors(key)}
    key_ok = 0 if row.key.strip().upper() in keys else 1
    # Prefer exact Camelot family matches; still allow if key filter soft?
    # Hard filter: must be neighbor set
    if key_ok != 0:
        return None
    return (key_ok, abs(row.bpm - bpm), abs(row.energy - energy), row.scene_slot)


@dataclass
class Suggestion:
    track: TrackRow
    rank: int


class DiceEngine:
    """Stateful dice roller with AI mute and never-SAFE invariant."""

    def __init__(
        self,
        rows: Sequence[TrackRow],
        *,
        profile: str = "club",
        muted: bool = True,
        bpm_tol: float = 2.0,
        energy_tol: int = 2,
        seed: int | None = None,
    ) -> None:
        if profile not in PROFILES:
            raise DiceError(f"profile must be one of {sorted(PROFILES)}")
        self.rows = list(rows)
        self.profile = profile
        self.muted = muted
        self.bpm_tol = bpm_tol
        self.energy_tol = energy_tol
        self._rng = random.Random(seed)
        self.pending: TrackRow | None = None
        self._cursor = 0

    def set_mute(self, muted: bool) -> None:
        self.muted = bool(muted)

    def set_profile(self, profile: str) -> None:
        if profile not in PROFILES:
            raise DiceError(f"profile must be one of {sorted(PROFILES)}")
        self.profile = profile
        self.pending = None
        self._cursor = 0

    def candidates(
        self,
        *,
        key: str,
        energy: int,
        bpm: float,
    ) -> list[TrackRow]:
        out: list[TrackRow] = []
        for row in self.rows:
            if row.is_safe:
                continue  # hard rule: never suggest SAFE
            if row.role != "palette":
                continue
            if not _profile_match(row, self.profile):
                continue
            scored = _score(
                row,
                key=key,
                energy=energy,
                bpm=bpm,
                bpm_tol=self.bpm_tol,
                energy_tol=self.energy_tol,
            )
            if scored is None:
                continue
            out.append(row)
        out.sort(
            key=lambda r: _score(
                r,
                key=key,
                energy=energy,
                bpm=bpm,
                bpm_tol=self.bpm_tol,
                energy_tol=self.energy_tol,
            )
            or (9, 999.0, 999, r.scene_slot)
        )
        return out

    def suggest(
        self,
        *,
        key: str,
        energy: int,
        bpm: float,
        walk: bool = True,
    ) -> TrackRow:
        if self.muted:
            raise DiceError("AI muted — dice blocked")
        cands = self.candidates(key=key, energy=energy, bpm=bpm)
        if not cands:
            raise DiceError("no palette candidates for filters (SAFE excluded)")
        if walk:
            pick = cands[self._cursor % len(cands)]
            self._cursor += 1
        else:
            pick = self._rng.choice(cands)
        self.pending = pick
        return pick

    def commit(self) -> TrackRow:
        if self.muted:
            raise DiceError("AI muted — commit blocked")
        if self.pending is None:
            raise DiceError("nothing pending — dice first")
        if self.pending.is_safe:
            raise DiceError("refusing to commit SAFE row")
        track = self.pending
        return track

    def skip(self) -> None:
        self.pending = None


def suggest(
    rows: Iterable[TrackRow],
    *,
    profile: str,
    key: str,
    energy: int,
    bpm: float,
    muted: bool = False,
) -> list[TrackRow]:
    """Stateless ranked palette list (SAFE never included)."""
    eng = DiceEngine(list(rows), profile=profile, muted=muted)
    if muted:
        raise DiceError("AI muted — dice blocked")
    return eng.candidates(key=key, energy=energy, bpm=bpm)


def palette_scene_index(scene_slot: str) -> int | None:
    """Map pal-1..pal-8 → Live scene indices 8..15."""
    if not scene_slot.startswith("pal-"):
        return None
    try:
        n = int(scene_slot.split("-", 1)[1])
    except ValueError:
        return None
    if 1 <= n <= 8:
        return 7 + n  # pal-1 → 8
    return None
