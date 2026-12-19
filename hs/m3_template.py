from __future__ import annotations

import json
import math
import random
from collections import defaultdict
from pathlib import Path
from typing import Any

from hs.segment import hs_persona_segment

TOP_K = 80
TAIL_PROB = 0.08
TAIL_K = 400
SCORE_TEMPERATURE = 2.5

PERSONA_WEIGHTS = {
    "employment": 3.0,
    "fixed_workplace": 2.0,
    "work_hours_type": 1.5,
    "student_level": 2.0,
    "age": 1.5,
    "gender": 0.8,
    "income": 0.8,
    "has_car_license": 0.7,
    "hh_has_vehicle": 0.7,
    "home_area": 0.7,
    "dwelling": 0.4,
    "ethnic": 0.3,
}

_TEMPLATES_BY_SEG = None
_UNIVERSAL_POOL = None


def _load(index_dir: Path):
    global _TEMPLATES_BY_SEG, _UNIVERSAL_POOL
    if _TEMPLATES_BY_SEG is None:
        by_seg = defaultdict(list)
        universal = []
        with open(index_dir / "templates.jsonl") as f:
            for line in f:
                if not line.strip():
                    continue
                t = json.loads(line)
                if not t.get("makes_trip"):
                    continue
                item = {
                    "segment": tuple(t["segment"]),
                    "persona": t.get("persona", {}),
                    "diary": t["diary"],
                }
                by_seg[item["segment"]].append(item)
                universal.append(item)
        _TEMPLATES_BY_SEG = dict(by_seg)
        _UNIVERSAL_POOL = universal
    return _TEMPLATES_BY_SEG, _UNIVERSAL_POOL


def _candidate_pool(db, universal, seg):
    return db.get(seg) or universal


def _score(query: dict[str, Any], cand: dict[str, Any]) -> float:
    cp = cand.get("persona", {})
    score = 0.0
    for key, weight in PERSONA_WEIGHTS.items():
        if query.get(key) is not None and query.get(key) == cp.get(key):
            score += weight
    q_hh = query.get("hh_size")
    c_hh = cp.get("hh_size")
    if q_hh is not None and c_hh is not None:
        try:
            score += max(0.0, 0.6 - 0.15 * abs(float(q_hh) - float(c_hh)))
        except (TypeError, ValueError):
            pass
    q_veh = query.get("hh_vehicle_count")
    c_veh = cp.get("hh_vehicle_count")
    if q_veh is not None and c_veh is not None:
        try:
            score += max(0.0, 0.5 - 0.2 * abs(float(q_veh) - float(c_veh)))
        except (TypeError, ValueError):
            pass
    return score


def _weighted_choice(scored, rng: random.Random):
    best = scored[0][0]
    weights = [math.exp((score - best) / max(SCORE_TEMPERATURE, 1e-6)) for score, _ in scored]
    total = sum(weights) or 1.0
    r = rng.random() * total
    acc = 0.0
    for weight, (_, item) in zip(weights, scored):
        acc += weight
        if r <= acc:
            return item
    return scored[-1][1]


def sample_diary_template(
    persona: dict[str, Any], rng: random.Random, index_dir: Path
) -> list[str]:
    db, universal = _load(index_dir)
    seg = hs_persona_segment(persona)
    pool = _candidate_pool(db, universal, seg)
    scored = sorted(
        ((_score(persona, item), item) for item in pool), key=lambda x: x[0], reverse=True
    )
    if not scored:
        return ["Home"] * 24

    if rng.random() < TAIL_PROB:
        candidates = scored[: min(TAIL_K, len(scored))]
    else:
        candidates = scored[: min(TOP_K, len(scored))]
    chosen = _weighted_choice(candidates, rng)
    return list(chosen["diary"])
