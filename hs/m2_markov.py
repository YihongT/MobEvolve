from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any

from frozen.common import ACTIVITIES, N_SLOTS
from hs.segment import hs_persona_segment

LAMBDA_TRANS = 0.5
MORNING_LAMBDA_TRANS = 0.25
MORNING_ACTIVATION_SLOTS = {6, 7, 8, 9, 10, 11}
COMMUTE_PEAK_LAMBDA_TRANS = 0.10
COMMUTE_PEAK_SLOTS = {6, 7, 8}
MIDDAY_WORK_LAMBDA_TRANS = 0.30
MIDDAY_WORK_SLOTS = {12, 13, 14, 15, 16}
EVENING_RETURN_LAMBDA_TRANS = 0.15
EVENING_RETURN_SLOTS = {17, 18, 19, 20, 21}
NIGHT_BOUNDARY_LAMBDA_TRANS = 0.10
NIGHT_BOUNDARY_SLOTS = {5, 22, 23}

_MARGINALS = None
_TRANS = None


def _load(index_dir: Path):
    global _MARGINALS, _TRANS
    if _MARGINALS is None:
        with open(index_dir / "slot_marginals.json") as f:
            _MARGINALS = json.load(f)
    if _TRANS is None:
        with open(index_dir / "transitions.json") as f:
            _TRANS = json.load(f)
    return _MARGINALS, _TRANS


def _mix(marg: dict[str, float], trans: dict[str, float], lam: float) -> dict[str, float]:
    out = {}
    eps = 1e-9
    for a in ACTIVITIES:
        out[a] = math.pow(max(marg[a], eps), 1 - lam) * math.pow(max(trans.get(a, eps), eps), lam)
    Z = sum(out.values()) or 1.0
    return {a: v / Z for a, v in out.items()}


def _sample(probs: dict[str, float], rng: random.Random) -> str:
    r = rng.random()
    acc = 0.0
    for a in ACTIVITIES:
        acc += probs.get(a, 0.0)
        if r < acc:
            return a
    return ACTIVITIES[-1]


def _lambda_for_slot(h: int) -> float:
    if h in COMMUTE_PEAK_SLOTS:
        return COMMUTE_PEAK_LAMBDA_TRANS
    if h in NIGHT_BOUNDARY_SLOTS:
        return NIGHT_BOUNDARY_LAMBDA_TRANS
    if h in MORNING_ACTIVATION_SLOTS:
        return MORNING_LAMBDA_TRANS
    if h in MIDDAY_WORK_SLOTS:
        return MIDDAY_WORK_LAMBDA_TRANS
    if h in EVENING_RETURN_SLOTS:
        return EVENING_RETURN_LAMBDA_TRANS
    return LAMBDA_TRANS


def sample_diary_markov(persona: dict[str, Any], rng: random.Random, index_dir: Path) -> list[str]:
    M, T = _load(index_dir)
    seg = ",".join(hs_persona_segment(persona))
    slots = M.get(seg) or M["*,*,*"]
    trans = T.get(seg) or T["*,*,*"]

    out: list[str] = []
    prev: str | None = None
    for h in range(N_SLOTS):
        if prev is None:
            probs = slots[h]
        else:
            probs = _mix(slots[h], trans.get(prev, {}), _lambda_for_slot(h))
        a = _sample(probs, rng)
        out.append(a)
        prev = a
    return out
