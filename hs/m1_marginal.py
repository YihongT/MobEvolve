from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

from frozen.common import ACTIVITIES, N_SLOTS
from hs.segment import hs_persona_segment

_MARGINALS = None


def _load(index_dir: Path):
    global _MARGINALS
    if _MARGINALS is None:
        with open(index_dir / "slot_marginals.json") as f:
            _MARGINALS = json.load(f)
    return _MARGINALS


def _sample_from_probs(probs: dict[str, float], rng: random.Random) -> str:
    r = rng.random()
    acc = 0.0
    for a in ACTIVITIES:
        acc += probs.get(a, 0.0)
        if r < acc:
            return a
    return ACTIVITIES[-1]


def sample_diary_marginal(
    persona: dict[str, Any], rng: random.Random, index_dir: Path
) -> list[str]:
    M = _load(index_dir)
    seg = ",".join(hs_persona_segment(persona))
    slots = M.get(seg) or M["*,*,*"]
    return [_sample_from_probs(slots[h], rng) for h in range(N_SLOTS)]
