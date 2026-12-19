from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from frozen.common import ACTIVITY_INDEX, N_SLOTS, load_jsonl


def t1_length(pred_recs: list[dict]) -> dict[str, Any]:
    bad = []
    for r in pred_recs:
        if not isinstance(r.get("diary"), list) or len(r["diary"]) != N_SLOTS:
            bad.append(
                {
                    "person_id": r.get("person_id"),
                    "got": len(r.get("diary", []))
                    if isinstance(r.get("diary"), list)
                    else "not-a-list",
                }
            )
    return {
        "name": "T1_length_24",
        "passed": len(bad) == 0,
        "n_bad": len(bad),
        "examples": bad[:5],
    }


def t2_valid_activities(pred_recs: list[dict]) -> dict[str, Any]:
    bad = []
    for r in pred_recs:
        d = r.get("diary")
        if not isinstance(d, list):
            d = []
        for i, a in enumerate(d):
            if not isinstance(a, str) or a not in ACTIVITY_INDEX:
                bad.append({"person_id": r.get("person_id"), "slot": i, "got": a})
                break
    return {
        "name": "T2_valid_activities",
        "passed": len(bad) == 0,
        "n_bad": len(bad),
        "examples": bad[:5],
    }


def t4_stayhome_consistency(pred_recs: list[dict], real_recs: list[dict]) -> dict[str, Any]:
    real_by_id = {r["person_id"]: r for r in real_recs}
    bad = []
    n_check = 0
    for r in pred_recs:
        real = real_by_id.get(r["person_id"])
        if real is None:
            continue
        persona = real.get("persona", {})
        must_stay = persona.get("mobility") == "No"
        if must_stay:
            n_check += 1
            d = r.get("diary")
            if not isinstance(d, list):
                d = []
            if not all(a == "Home" for a in d):
                bad.append(
                    {"person_id": r["person_id"], "n_non_home": sum(1 for a in d if a != "Home")}
                )
    return {
        "name": "T4_stayhome_consistency",
        "passed": len(bad) == 0,
        "n_checked": n_check,
        "n_bad": len(bad),
        "examples": bad[:5],
        "note": "only persons with mobility=='No' (cannot move at all)",
    }


def run_all(
    pred_path: str | Path, real_path: str | Path, train_path: str | Path
) -> dict[str, Any]:
    pred = load_jsonl(pred_path)
    real = load_jsonl(real_path)
    tests = [
        t1_length(pred),
        t2_valid_activities(pred),
        t4_stayhome_consistency(pred, real),
    ]
    return {
        "all_passed": all(t["passed"] for t in tests),
        "tests": tests,
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 4:
        print("usage: python -m tests.regression <pred.jsonl> <real.jsonl> <train.jsonl>")
        sys.exit(1)
    res = run_all(*sys.argv[1:])
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["all_passed"] else 1)
