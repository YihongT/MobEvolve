from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from frozen.behavior import diagnostics
from frozen.common import (
    ACTIVITIES,
    N_SLOTS,
    load_jsonl,
    persona_segment,
    validate_diary,
)


def _normalize(counter: Counter, keys=None) -> dict[str, float]:
    if keys is None:
        keys = ACTIVITIES
    tot = sum(counter[k] for k in keys)
    if tot <= 0:
        return {k: 1.0 / len(keys) for k in keys}
    return {k: counter[k] / tot for k in keys}


def _jsd(p: dict[str, float], q: dict[str, float], keys=None) -> float:

    if keys is None:
        keys = sorted(set(p) | set(q))
    keys = list(keys)

    def kl(a, b):
        s = 0.0
        for k in keys:
            ai = a.get(k, 0.0)
            bi = b.get(k, 0.0)
            if ai > 0 and bi > 0:
                s += ai * math.log2(ai / bi)
        return s

    m = {k: 0.5 * (p.get(k, 0.0) + q.get(k, 0.0)) for k in keys}
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)


def _slot_marginals(records: list[dict]) -> list[dict[str, float]]:

    out = []
    for h in range(N_SLOTS):
        c = Counter()
        for r in records:
            c[r["diary"][h]] += 1
        out.append(_normalize(c))
    return out


def _activity_share(records: list[dict]) -> dict[str, float]:
    c = Counter()
    for r in records:
        for a in r["diary"]:
            c[a] += 1
    return _normalize(c)


def _pair_transition(records: list[dict]) -> dict[str, float]:

    c = Counter()
    for r in records:
        d = r["diary"]
        for t in range(N_SLOTS - 1):
            c[f"{d[t]}->{d[t + 1]}"] += 1
    keys = [f"{a}->{b}" for a in ACTIVITIES for b in ACTIVITIES]
    return _normalize(c, keys=keys)


def slot_marginal_jsd(real_recs, pred_recs):
    real_m = _slot_marginals(real_recs)
    pred_m = _slot_marginals(pred_recs)
    per_slot = [_jsd(real_m[h], pred_m[h], keys=ACTIVITIES) for h in range(N_SLOTS)]
    return per_slot, sum(per_slot) / N_SLOTS, max(per_slot)


def activity_share_jsd(real_recs, pred_recs):
    return _jsd(_activity_share(real_recs), _activity_share(pred_recs), keys=ACTIVITIES)


def pair_transition_jsd(real_recs, pred_recs):
    p_keys = [f"{a}->{b}" for a in ACTIVITIES for b in ACTIVITIES]
    return _jsd(_pair_transition(real_recs), _pair_transition(pred_recs), keys=p_keys)


def per_person_paired(real_recs, pred_recs):

    real_by_id = {r["person_id"]: r for r in real_recs}
    pred_by_id = {r["person_id"]: r for r in pred_recs}
    common = sorted(set(real_by_id) & set(pred_by_id))
    if not common:
        return 0.0, 0.0, 0.0

    n_match = 0
    n_total = 0

    tp = Counter()
    fp = Counter()
    fn = Counter()
    n_real_act = Counter()
    nonhome_correct = 0
    nonhome_total = 0
    for pid in common:
        r = real_by_id[pid]["diary"]
        p = pred_by_id[pid]["diary"]
        for h in range(N_SLOTS):
            n_total += 1
            n_real_act[r[h]] += 1
            if r[h] == p[h]:
                n_match += 1
                tp[r[h]] += 1
            else:
                fp[p[h]] += 1
                fn[r[h]] += 1
            if r[h] != "Home":
                nonhome_total += 1
                if r[h] == p[h]:
                    nonhome_correct += 1

    slot_acc = n_match / max(n_total, 1)

    f1_weighted = 0.0
    for a in ACTIVITIES:
        prec = tp[a] / max(tp[a] + fp[a], 1)
        rec = tp[a] / max(tp[a] + fn[a], 1)
        f1 = 2 * prec * rec / max(prec + rec, 1e-12)
        f1_weighted += f1 * (n_real_act[a] / max(n_total, 1))
    nonhome_recall = nonhome_correct / max(nonhome_total, 1)
    return slot_acc, f1_weighted, nonhome_recall


def per_segment(real_recs, pred_recs, min_support=30):

    by_seg_real = defaultdict(list)
    by_seg_pred = defaultdict(list)
    for r in real_recs:
        by_seg_real[persona_segment(r["persona"])].append(r)
    pred_by_id = {r["person_id"]: r for r in pred_recs}
    for r in real_recs:
        if r["person_id"] in pred_by_id:
            by_seg_pred[persona_segment(r["persona"])].append(pred_by_id[r["person_id"]])

    seg_jsd_mean = {}
    seg_slot_acc = {}
    for seg, rs in by_seg_real.items():
        if len(rs) < min_support:
            continue
        ps = by_seg_pred.get(seg, [])
        if not ps:
            continue
        _, mean_jsd, _ = slot_marginal_jsd(rs, ps)
        acc, _, _ = per_person_paired(rs, ps)
        seg_jsd_mean[seg] = mean_jsd
        seg_slot_acc[seg] = acc

    if not seg_jsd_mean:
        return {
            "per_seg_jsd_mean_max": 0.0,
            "per_seg_slot_acc_min": 1.0,
            "worst_seg_jsd": None,
            "worst_seg_acc": None,
            "n_segments": 0,
        }

    max_jsd_seg = max(seg_jsd_mean.items(), key=lambda x: x[1])
    min_acc_seg = min(seg_slot_acc.items(), key=lambda x: x[1])
    return {
        "per_seg_jsd_mean_max": max_jsd_seg[1],
        "per_seg_slot_acc_min": min_acc_seg[1],
        "worst_seg_jsd": list(max_jsd_seg[0]),
        "worst_seg_acc": list(min_acc_seg[0]),
        "n_segments": len(seg_jsd_mean),
        "seg_jsd_breakdown": {",".join(k): v for k, v in seg_jsd_mean.items()},
        "seg_acc_breakdown": {",".join(k): v for k, v in seg_slot_acc.items()},
    }


def evaluate(real_path: str | Path, pred_path: str | Path, *, final=False) -> dict[str, Any]:
    real = load_jsonl(real_path)
    pred = load_jsonl(pred_path)

    real_ids = {r["person_id"] for r in real}
    pred_ids = {r["person_id"] for r in pred}
    if (
        not real
        or real_ids != pred_ids
        or len(real_ids) != len(real)
        or len(pred_ids) != len(pred)
    ):
        raise ValueError("Expected identical, nonempty sets of unique person IDs")
    for r in real:
        ok, msg = validate_diary(r.get("diary"))
        if not ok:
            raise ValueError(f"Invalid reference diary: {msg}")

    invalid = []
    for r in pred:
        ok, msg = validate_diary(r.get("diary"))
        if not ok:
            invalid.append({"person_id": r.get("person_id"), "msg": msg})
    if invalid:
        return {
            "error": "invalid_predictions",
            "n_invalid": len(invalid),
            "examples": invalid[:5],
        }

    per_slot_jsd, jsd_mean, jsd_max = slot_marginal_jsd(real, pred)
    act_jsd = activity_share_jsd(real, pred)
    pair_jsd = pair_transition_jsd(real, pred)
    slot_acc, wf1, nhr = per_person_paired(real, pred)
    seg = per_segment(real, pred)

    individual = (1 - slot_acc) + (1 - wf1)
    distribution = (
        jsd_mean + 2 * jsd_max + act_jsd + 1.5 * pair_jsd + 2 * seg["per_seg_jsd_mean_max"]
    )
    composite = individual + distribution
    scores = {"individual": individual, "distribution": distribution, "composite": composite}
    if final:
        terms = diagnostics(real, pred, _normalize, _jsd)
        scores.update(
            behavior_terms=terms,
            behavior=sum(terms.values()),
            overall=composite + sum(terms.values()),
        )

    return {
        "n_real": len(real),
        "n_pred": len(pred),
        "slot_marginal_jsd_mean": jsd_mean,
        "slot_marginal_jsd_max": jsd_max,
        "slot_marginal_jsd_per_slot": per_slot_jsd,
        "activity_share_jsd": act_jsd,
        "pair_transition_jsd": pair_jsd,
        "slot_accuracy": slot_acc,
        "weighted_f1": wf1,
        "nonhome_recall": nhr,
        "per_seg_jsd_mean_max": seg["per_seg_jsd_mean_max"],
        "per_seg_slot_acc_min": seg["per_seg_slot_acc_min"],
        "worst_seg_jsd": seg["worst_seg_jsd"],
        "worst_seg_acc": seg["worst_seg_acc"],
        "n_segments_eval": seg["n_segments"],
        "seg_jsd_breakdown": seg.get("seg_jsd_breakdown", {}),
        "seg_acc_breakdown": seg.get("seg_acc_breakdown", {}),
        **scores,
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("usage: python -m frozen.evaluate <real.jsonl> <pred.jsonl>")
        sys.exit(1)
    res = evaluate(sys.argv[1], sys.argv[2])
    print(json.dumps(res, indent=2))
