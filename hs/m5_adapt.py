from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any

from frozen.common import ACTIVITIES, N_SLOTS
from hs.segment import hs_persona_segment

BASE_ADAPT_PROB = 0.0
LOW_MARGINAL_ADAPT_PROB = 0.18
LOW_MARGINAL_THRESHOLD = 0.025
EDGE_SLOT_ADAPT_PROB = 0.0
EDGE_SLOTS = {5, 6, 7, 8, 17, 18, 19, 22, 23}

TEMPLATE_BONUS = 80.0
MARGINAL_POWER = 0.55
TRANSITION_POWER = 0.25
EPS = 1e-9

_MARGINALS = None
_TRANSITIONS = None


def _load(index_dir: Path):
    global _MARGINALS, _TRANSITIONS
    if _MARGINALS is None:
        with open(index_dir / "slot_marginals.json") as f:
            _MARGINALS = json.load(f)
    if _TRANSITIONS is None:
        with open(index_dir / "transitions.json") as f:
            _TRANSITIONS = json.load(f)
    return _MARGINALS, _TRANSITIONS


def _sample(probs: dict[str, float], rng: random.Random) -> str:
    r = rng.random()
    acc = 0.0
    for a in ACTIVITIES:
        acc += probs.get(a, 0.0)
        if r < acc:
            return a
    return ACTIVITIES[-1]


def _adapt_probability(slot: int, template_act: str, marginal: dict[str, float]) -> float:
    p = BASE_ADAPT_PROB
    if slot in EDGE_SLOTS:
        p = max(p, EDGE_SLOT_ADAPT_PROB)
    if marginal.get(template_act, 0.0) < LOW_MARGINAL_THRESHOLD:
        p = max(p, LOW_MARGINAL_ADAPT_PROB)
    return p


def _combined_probs(
    template_act: str, marginal: dict[str, float], trans: dict[str, float] | None
) -> dict[str, float]:
    scores = {}
    for a in ACTIVITIES:
        template_weight = TEMPLATE_BONUS if a == template_act else 1.0
        score = template_weight
        score *= math.pow(max(marginal.get(a, 0.0), EPS), MARGINAL_POWER)
        if trans is not None:
            score *= math.pow(max(trans.get(a, 0.0), EPS), TRANSITION_POWER)
        scores[a] = score
    total = sum(scores.values()) or 1.0
    return {a: scores[a] / total for a in ACTIVITIES}


def adapt_template(
    template: list[str], persona: dict[str, Any], rng: random.Random, index_dir: Path
) -> list[str]:
    M, T = _load(index_dir)
    seg = ",".join(hs_persona_segment(persona))
    slots = M.get(seg) or M["*,*,*"]
    trans = T.get(seg) or T["*,*,*"]

    out: list[str] = []
    prev: str | None = None
    for h in range(N_SLOTS):
        template_act = template[h] if h < len(template) and template[h] in ACTIVITIES else "Home"
        marginal = slots[h]
        p_adapt = _adapt_probability(h, template_act, marginal)
        if p_adapt <= 0.0 or rng.random() >= p_adapt:
            chosen = template_act
        else:
            prev_trans = trans.get(prev, {}) if prev is not None else None
            probs = _combined_probs(template_act, marginal, prev_trans)
            chosen = _sample(probs, rng)
        out.append(chosen)
        prev = chosen
    return out
