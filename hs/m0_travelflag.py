from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

from hs.segment import hs_persona_segment

_RATES = None


def _fixed_workplace_rate_key(seg_key: str, fixed_workplace) -> str:
    return f"{seg_key}|fixed_workplace={fixed_workplace!r}"


def _employment_workplace_rate_key(seg_key: str, employment, fixed_workplace) -> str:
    return f"{seg_key}|employment={employment!r}|fixed_workplace={fixed_workplace!r}"


def _load(index_dir: Path):
    global _RATES
    if _RATES is None:
        with open(index_dir / "travel_rate_by_segment.json") as f:
            _RATES = json.load(f)
    return _RATES


def decide_travel(persona: dict[str, Any], rng: random.Random, index_dir: Path) -> bool:
    rates = _load(index_dir)
    seg = ",".join(hs_persona_segment(persona))
    fw = persona.get("fixed_workplace")
    emp_fw_key = _employment_workplace_rate_key(seg, persona.get("employment"), fw)
    fw_key = _fixed_workplace_rate_key(seg, fw)
    rate_entry = rates.get(emp_fw_key, rates.get(fw_key, rates.get(seg, rates.get("*,*,*", {}))))
    rate = rate_entry.get("rate", 0.85)

    if persona.get("mobility") == "No":
        return False
    return rng.random() < rate
