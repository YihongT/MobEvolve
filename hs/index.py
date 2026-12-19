from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

from frozen.common import (
    ACTIVITIES,
    N_SLOTS,
    TRAIN_PATH,
    load_jsonl,
    validate_diary,
)
from hs.segment import hs_persona_segment

HP = {
    "alpha_smooth_slot": 0.5,
    "alpha_smooth_trans": 0.1,
    "min_segment_support": 30,
    "parent_backoff_weight": 0.75,
    "min_fixed_workplace_support": 30,
    "min_employment_workplace_support": 20,
    "fixed_workplace_shrink": 3.0,
}

INDEX_DIR = Path(__file__).resolve().parent / "index_artifacts"


def _parent_segment(seg):

    age, emp, wd = seg
    if age != "*":
        return ("*", emp, wd)
    if emp != "*":
        return ("*", "*", wd)
    if wd != "*":
        return ("*", "*", "*")
    return None


def _add_smooth(counter: Counter, alpha: float):
    out = {a: counter.get(a, 0) + alpha for a in ACTIVITIES}
    tot = sum(out.values())
    return {a: v / tot for a, v in out.items()}


def _blend(child: dict, parent: dict, w_parent: float):
    return {a: (1 - w_parent) * child[a] + w_parent * parent[a] for a in ACTIVITIES}


def build_slot_marginals(records, hp):

    raw = defaultdict(lambda: [Counter() for _ in range(N_SLOTS)])
    counts_by_seg = Counter()
    for r in records:
        if not r.get("makes_trip"):
            continue
        seg = hs_persona_segment(r["persona"])
        counts_by_seg[seg] += 1
        for h, a in enumerate(r["diary"]):
            raw[seg][h][a] += 1

    parent_levels = defaultdict(lambda: [Counter() for _ in range(N_SLOTS)])
    for seg, slot_counters in raw.items():
        age, emp, wd = seg
        for parent in [("*", emp, wd), ("*", "*", wd), ("*", "*", "*")]:
            for h in range(N_SLOTS):
                parent_levels[parent][h].update(slot_counters[h])

    out = {}
    for seg, slot_counters in raw.items():
        seg_str = ",".join(seg)
        support = counts_by_seg[seg]
        child_slots = [
            _add_smooth(slot_counters[h], hp["alpha_smooth_slot"]) for h in range(N_SLOTS)
        ]
        if support < hp["min_segment_support"]:
            p = _parent_segment(seg)
            while p is not None:
                if sum(sum(c.values()) for c in parent_levels[p]) > 0:
                    break
                p = _parent_segment(p)
            if p is not None:
                parent_slots = [
                    _add_smooth(parent_levels[p][h], hp["alpha_smooth_slot"])
                    for h in range(N_SLOTS)
                ]

                w = hp["parent_backoff_weight"] * (
                    1.0 - min(support, hp["min_segment_support"]) / hp["min_segment_support"]
                )
                child_slots = [_blend(c, pa, w) for c, pa in zip(child_slots, parent_slots)]
        out[seg_str] = child_slots

    p = ("*", "*", "*")
    out[",".join(p)] = [
        _add_smooth(parent_levels[p][h], hp["alpha_smooth_slot"]) for h in range(N_SLOTS)
    ]
    return out


def build_transitions(records, hp):

    raw = defaultdict(lambda: defaultdict(Counter))
    for r in records:
        if not r.get("makes_trip"):
            continue
        seg = hs_persona_segment(r["persona"])
        d = r["diary"]
        for t in range(N_SLOTS - 1):
            raw[seg][d[t]][d[t + 1]] += 1
    parent_pool = defaultdict(lambda: defaultdict(Counter))
    for seg, mat in raw.items():
        for parent in [("*", seg[1], seg[2]), ("*", "*", seg[2]), ("*", "*", "*")]:
            for a, c in mat.items():
                parent_pool[parent][a].update(c)

    out = {}
    for seg, mat in raw.items():
        seg_str = ",".join(seg)
        out[seg_str] = {}
        for a in ACTIVITIES:
            out[seg_str][a] = _add_smooth(mat.get(a, Counter()), hp["alpha_smooth_trans"])
    p = ("*", "*", "*")
    out[",".join(p)] = {
        a: _add_smooth(parent_pool[p].get(a, Counter()), hp["alpha_smooth_trans"])
        for a in ACTIVITIES
    }
    return out


def _fixed_workplace_rate_key(seg_key: str, fixed_workplace) -> str:
    return f"{seg_key}|fixed_workplace={fixed_workplace!r}"


def _employment_workplace_rate_key(seg_key: str, employment, fixed_workplace) -> str:
    return f"{seg_key}|employment={employment!r}|fixed_workplace={fixed_workplace!r}"


def build_travel_rates(records):
    by_seg = defaultdict(lambda: [0, 0])
    by_seg_workplace = defaultdict(lambda: [0, 0])
    by_seg_employment_workplace = defaultdict(lambda: [0, 0])
    for r in records:
        seg = hs_persona_segment(r["persona"])
        by_seg[seg][1] += 1
        fw = r["persona"].get("fixed_workplace")
        emp = r["persona"].get("employment")
        by_seg_workplace[(seg, fw)][1] += 1
        by_seg_employment_workplace[(seg, emp, fw)][1] += 1
        if r.get("makes_trip"):
            by_seg[seg][0] += 1
            by_seg_workplace[(seg, fw)][0] += 1
            by_seg_employment_workplace[(seg, emp, fw)][0] += 1
    out = {
        ",".join(seg): {"n_travel": v[0], "n_total": v[1], "rate": v[0] / v[1] if v[1] else 0.5}
        for seg, v in by_seg.items()
    }
    min_support = HP["min_fixed_workplace_support"]
    shrink = HP["fixed_workplace_shrink"]
    for (seg, fw), v in by_seg_workplace.items():
        if v[1] < min_support:
            continue
        seg_key = ",".join(seg)
        base = out[seg_key]["rate"]
        rate = (v[0] + shrink * base) / (v[1] + shrink)
        out[_fixed_workplace_rate_key(seg_key, fw)] = {
            "n_travel": v[0],
            "n_total": v[1],
            "rate": rate,
            "parent_rate": base,
        }
    min_support = HP["min_employment_workplace_support"]
    for (seg, emp, fw), v in by_seg_employment_workplace.items():
        if v[1] < min_support:
            continue
        seg_key = ",".join(seg)
        base = out[seg_key]["rate"]
        rate = (v[0] + shrink * base) / (v[1] + shrink)
        out[_employment_workplace_rate_key(seg_key, emp, fw)] = {
            "n_travel": v[0],
            "n_total": v[1],
            "rate": rate,
            "parent_rate": base,
        }
    out["*,*,*"] = {
        "n_travel": sum(v[0] for v in by_seg.values()),
        "n_total": sum(v[1] for v in by_seg.values()),
    }
    out["*,*,*"]["rate"] = out["*,*,*"]["n_travel"] / max(out["*,*,*"]["n_total"], 1)
    return out


def main():
    INDEX_DIR.mkdir(exist_ok=True)
    print(f"Loading {TRAIN_PATH} ...")
    records = load_jsonl(TRAIN_PATH)
    if not records or len({r["person_id"] for r in records}) != len(records):
        raise ValueError("Training requires a nonempty split with unique person IDs")
    for i, r in enumerate(records, 1):
        if not isinstance(r.get("makes_trip"), bool) or not isinstance(r.get("persona"), dict):
            raise ValueError(
                f"Expected a boolean makes_trip and persona object on training line {i}"
            )
        ok, msg = validate_diary(r.get("diary"))
        if not ok:
            raise ValueError(f"Training line {i}: {msg}")
    if not any(r["makes_trip"] for r in records):
        raise ValueError("Training requires at least one trip maker")
    print(f"  {len(records)} training records")

    print("Building slot marginals ...")
    sm = build_slot_marginals(records, HP)
    with open(INDEX_DIR / "slot_marginals.json", "w") as f:
        json.dump(sm, f)
    print(f"  {len(sm)} segment-keys")

    print("Building transitions ...")
    tr = build_transitions(records, HP)
    with open(INDEX_DIR / "transitions.json", "w") as f:
        json.dump(tr, f)
    print(f"  {len(tr)} segment-keys")

    print("Building travel rates ...")
    rates = build_travel_rates(records)
    with open(INDEX_DIR / "travel_rate_by_segment.json", "w") as f:
        json.dump(rates, f)

    print("Writing template pool ...")
    with open(INDEX_DIR / "templates.jsonl", "w") as f:
        for r in records:
            f.write(
                json.dumps(
                    {
                        "person_id": r["person_id"],
                        "segment": hs_persona_segment(r["persona"]),
                        "persona": r["persona"],
                        "diary": r["diary"],
                        "makes_trip": r.get("makes_trip"),
                    }
                )
                + "\n"
            )

    with open(INDEX_DIR / "hyperparams.json", "w") as f:
        json.dump(HP, f, indent=2)

    print("Done.")


if __name__ == "__main__":
    main()
