from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from frozen.common import (
    ACTIVITIES,
    N_SLOTS,
    load_jsonl,
    persona_segment,
    save_jsonl,
)
from frozen.evaluate import evaluate
from tests.regression import run_all as run_hard_tests

ROOT = Path(__file__).resolve().parent
SEED = 2026
TRAIN = ROOT / "frozen" / "data" / "train.jsonl"
VAL = ROOT / "frozen" / "data" / "val.jsonl"
TEST = ROOT / "frozen" / "data" / "test.jsonl"


def relpath(path: Path) -> str:
    return os.path.relpath(path, ROOT)


def auto_run_id(runs_dir) -> str:
    runs_dir.mkdir(exist_ok=True)
    nums = []
    for d in runs_dir.iterdir():
        if not d.is_dir():
            continue
        prefix = d.name.partition("_")[0]
        if prefix.isdecimal():
            nums.append(int(prefix))
    return f"{(max(nums) + 1) if nums else 0:03d}_run"


def latest_accepted_run() -> Path | None:
    history = ROOT / "trials.jsonl"
    if not history.exists():
        return None
    for row in reversed(history.read_text().splitlines()):
        trial = json.loads(row)
        if trial["accepted"] and trial["eval_set"] == "val":
            return ROOT / "runs" / trial["run_id"]
    return None


def snapshot_hs(out_dir: Path):
    src = ROOT / "hs"
    dst = out_dir / "hs_snapshot"
    dst.mkdir()
    for path in src.glob("*.py"):
        shutil.copyfile(path, dst / path.name)


def make_diff_patch(out_dir: Path, parent_run: Path | None):
    if parent_run is None:
        (out_dir / "diff.patch").write_text("(no parent run)\n")
        return
    a = parent_run / "hs_snapshot"
    b = out_dir / "hs_snapshot"
    files = {p.name for folder in (a, b) for p in folder.glob("*.py")}

    def lines(path):
        return path.read_text().splitlines(keepends=True) if path.exists() else []

    patch = []
    for name in sorted(files):
        patch.extend(
            difflib.unified_diff(
                lines(a / name), lines(b / name), relpath(a / name), relpath(b / name)
            )
        )
    (out_dir / "diff.patch").write_text("".join(patch) or "(no differences)\n")


def generate_predictions(records, rng):
    from hs.generate import generate_one

    preds = []
    for r in records:
        diary = generate_one(r["persona"], rng)
        preds.append(
            {
                "person_id": r["person_id"],
                "household_id": r.get("household_id"),
                "persona": r["persona"],
                "diary": diary,
            }
        )
    return preds


def analyze_failures(real_recs, pred_recs, metrics, parent_metrics=None):

    report = {}
    report["composite"] = metrics["composite"]
    report["main_metrics"] = {
        k: metrics.get(k)
        for k in (
            "slot_marginal_jsd_mean",
            "slot_marginal_jsd_max",
            "activity_share_jsd",
            "pair_transition_jsd",
            "slot_accuracy",
            "weighted_f1",
            "nonhome_recall",
            "per_seg_jsd_mean_max",
            "per_seg_slot_acc_min",
        )
    }

    per_slot = metrics["slot_marginal_jsd_per_slot"]
    worst_hours = sorted(range(N_SLOTS), key=lambda i: -per_slot[i])[:5]
    worst_slots = []
    for h in worst_hours:
        rc = Counter()
        pc = Counter()
        for r in real_recs:
            rc[r["diary"][h]] += 1
        for r in pred_recs:
            pc[r["diary"][h]] += 1
        rn = sum(rc.values()) or 1
        pn = sum(pc.values()) or 1
        gaps = sorted(
            [
                {
                    "activity": a,
                    "real_share": rc[a] / rn,
                    "pred_share": pc[a] / pn,
                    "diff_pred_minus_real": pc[a] / pn - rc[a] / rn,
                }
                for a in ACTIVITIES
            ],
            key=lambda x: -abs(x["diff_pred_minus_real"]),
        )
        worst_slots.append(
            {
                "slot": h,
                "jsd": per_slot[h],
                "top_gap": gaps[0],
                "all_gaps": gaps,
            }
        )
    report["worst_slots"] = worst_slots

    report["worst_seg_jsd"] = metrics.get("worst_seg_jsd")
    report["worst_seg_acc"] = metrics.get("worst_seg_acc")
    report["seg_jsd_breakdown"] = metrics.get("seg_jsd_breakdown", {})
    report["seg_acc_breakdown"] = metrics.get("seg_acc_breakdown", {})

    real_by_id = {r["person_id"]: r["diary"] for r in real_recs}
    pred_by_id = {r["person_id"]: r["diary"] for r in pred_recs}
    confusion = Counter()
    for pid in sorted(set(real_by_id) & set(pred_by_id)):
        for h in range(N_SLOTS):
            r = real_by_id[pid][h]
            p = pred_by_id[pid][h]
            if r != p:
                confusion[(r, p)] += 1
    report["top_confusions"] = [
        {"real": r, "pred": p, "count": c} for (r, p), c in confusion.most_common(10)
    ]

    if metrics.get("worst_seg_acc"):
        seg_target = tuple(metrics["worst_seg_acc"])
        hourly = [Counter() for _ in range(N_SLOTS)]
        for r_real in real_recs:
            if persona_segment(r_real["persona"]) != seg_target:
                continue
            r_pred = pred_by_id.get(r_real["person_id"])
            if r_pred is None:
                continue
            for h in range(N_SLOTS):
                rr = r_real["diary"][h]
                pp = r_pred[h]
                if rr != pp:
                    hourly[h][f"{rr}->{pp}"] += 1
        report["worst_seg_hourly_confusions"] = [
            {"slot": h, "top_mistake": (hourly[h].most_common(1)[0] if hourly[h] else None)}
            for h in range(N_SLOTS)
        ]

    delta = {}
    if parent_metrics:
        keys = (
            "composite",
            "slot_marginal_jsd_mean",
            "slot_marginal_jsd_max",
            "activity_share_jsd",
            "pair_transition_jsd",
            "slot_accuracy",
            "weighted_f1",
            "nonhome_recall",
            "per_seg_jsd_mean_max",
            "per_seg_slot_acc_min",
        )
        for k in keys:
            if k in metrics and k in parent_metrics:
                v_new, v_old = metrics[k], parent_metrics[k]

                higher_better = k in (
                    "slot_accuracy",
                    "weighted_f1",
                    "nonhome_recall",
                    "per_seg_slot_acc_min",
                )
                improved = (v_new > v_old) if higher_better else (v_new < v_old)
                delta[k] = {
                    "old": v_old,
                    "new": v_new,
                    "diff": v_new - v_old,
                    "improved": improved,
                }
    report["delta_vs_parent"] = delta

    examples = []
    seen = set()
    for r_real in real_recs:
        r_pred = pred_by_id.get(r_real["person_id"])
        if r_pred is None:
            continue
        n_match = sum(1 for h in range(N_SLOTS) if r_real["diary"][h] == r_pred[h])

        if n_match >= 16:
            continue
        seg = persona_segment(r_real["persona"])
        if seg in seen:
            continue
        seen.add(seg)
        examples.append(
            {
                "person_id": r_real["person_id"],
                "segment": list(seg),
                "persona": {
                    k: r_real["persona"].get(k)
                    for k in (
                        "age",
                        "gender",
                        "employment",
                        "occupation",
                        "income",
                        "day_of_week",
                        "fixed_workplace",
                    )
                },
                "real_diary": r_real["diary"],
                "pred_diary": r_pred,
                "matching_slots": n_match,
            }
        )
        if len(examples) >= 12:
            break
    report["mismatch_examples"] = examples

    return report


def read_notes():
    path = ROOT / "CURRENT_NOTES.json"
    if not path.exists():
        return {}
    notes = json.loads(path.read_text())
    if not isinstance(notes, dict):
        raise ValueError("CURRENT_NOTES.json must be a JSON object")
    return notes


def record_trial(folder, hard, metrics, records, predictions, notes):
    parent = latest_accepted_run()
    previous = json.loads((parent / "val_metrics.json").read_text()) if parent else None
    valid = hard["all_passed"] and "error" not in metrics
    if not valid:
        accepted, reason = False, "Invalid output"
    elif previous is None:
        accepted, reason = True, "Baseline"
    else:
        accepted = metrics["composite"] <= previous["composite"]
        reason = f"Score change {metrics['composite'] - previous['composite']:+.6f}"
    failures = (
        metrics
        if "error" in metrics
        else analyze_failures(records, predictions, metrics, previous)
    )
    (folder / "val_failures.json").write_text(json.dumps(failures, indent=2))
    make_diff_patch(folder, parent)
    meta = {
        "run_id": folder.name,
        "parent_run": parent.name if parent else None,
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "eval_set": "val",
        "n_eval": len(records),
        "hard_passed": hard["all_passed"],
        "composite": metrics.get("composite"),
        "accepted": accepted,
        "accept_reason": reason,
    }
    (folder / "codex_notes.md").write_text("# Proposal\n\n" + json.dumps(notes, indent=2) + "\n")
    (folder / "trial_meta.json").write_text(json.dumps(meta, indent=2))
    trial = dict(meta, main_metrics=failures.get("main_metrics"), codex=notes)
    with (ROOT / "trials.jsonl").open("a") as log:
        log.write(json.dumps(trial) + "\n")
    selected = folder if accepted else parent
    brief = (
        f"Last trial: {folder.name}. Accepted: {accepted}. {reason}.\n"
        f"Selected generator: {selected.name if selected else 'none'}.\n"
        f"Read {relpath(folder)}/val_failures.json and {relpath(folder)}/diff.patch.\n"
        "Read prompts/constraints.md, prompts/round.md and trials.jsonl.\n"
        "Write CURRENT_NOTES.json with keys target_failure_mode, hypothesis, change, predicted_impact and lessons_used.\n"
        "Stop after writing notes. The caller runs evaluation.\n"
    )
    (ROOT / "NEXT_ROUND.md").write_text(brief)
    if (ROOT / "CURRENT_NOTES.json").exists():
        (ROOT / "CURRENT_NOTES.json").replace(folder / "proposal.json")
    print(f"{folder.name} | validation {meta['composite']} | accepted {accepted} | {reason}")


def agent_round():
    parent = latest_accepted_run()
    if not parent or (ROOT / "CURRENT_NOTES.json").exists():
        raise SystemExit("Start with an accepted baseline and no pending proposal.")

    def sources(folder):
        return {p.name: p.read_bytes() for p in folder.glob("*.py")}

    before = sources(parent / "hs_snapshot")
    if sources(ROOT / "hs") != before:
        raise SystemExit("Review local hs/ edits before starting automated search.")
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        shutil.copytree(parent / "hs_snapshot", work / "hs")
        for name in (
            "NEXT_ROUND.md",
            "trials.jsonl",
            "prompts/constraints.md",
            "prompts/round.md",
        ):
            dst = work / name
            dst.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / name, dst)
        latest = json.loads((ROOT / "trials.jsonl").read_text().splitlines()[-1])["run_id"]
        folder = work / "runs" / latest
        folder.mkdir(parents=True)
        for name in ("val_failures.json", "diff.patch"):
            shutil.copyfile(ROOT / "runs" / latest / name, folder / name)
        prompt = (work / "NEXT_ROUND.md").read_text() + (work / "prompts/round.md").read_text()
        subprocess.run(
            ["codex", "exec", "--skip-git-repo-check", "--sandbox", "workspace-write", "-"],
            cwd=work,
            input=prompt,
            text=True,
            check=True,
        )
        after = sources(work / "hs")
        changed = [name for name in before if after.get(name) != before[name]]
        if before.keys() != after.keys() or len(changed) != 1:
            raise SystemExit("Expected one edit to an existing generator module.")
        name = changed[0]
        notes = json.loads((work / "CURRENT_NOTES.json").read_text())
        if not isinstance(notes, dict) or not notes:
            raise SystemExit("Expected a proposal object.")
        compile(after[name], name, "exec")
        if sources(ROOT / "hs") != before:
            raise SystemExit("Source changed during agent run.")
        target = ROOT / "hs" / name
        notes_path = ROOT / "CURRENT_NOTES.json"
        notes_path.write_text(json.dumps(notes))
        target.write_bytes(after[name])
        accepted = False
        try:
            subprocess.run([sys.executable, "evolve.py"], cwd=ROOT, check=True)
            accepted = json.loads((ROOT / "trials.jsonl").read_text().splitlines()[-1])["accepted"]
        finally:
            if not accepted and target.read_bytes() == after[name]:
                target.write_bytes(before[name])


def main():
    parser = argparse.ArgumentParser(description="Evaluate the current MobEvolve generator")
    parser.add_argument("--run-id")
    parser.add_argument(
        "--final-test", action="store_true", help="Evaluate once on the reserved test split"
    )
    args = parser.parse_args()
    split = TEST if args.final_test else VAL
    for path in (TRAIN, split):
        if not path.is_file():
            parser.error(f"Missing {relpath(path)}. For a synthetic example, run python3 demo.py")
    base = ROOT / ("held_out" if args.final_test else "runs")
    run_id = args.run_id or auto_run_id(base)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", run_id):
        parser.error("Invalid run name")
    folder = base / run_id
    if folder.exists():
        parser.error(f"{relpath(folder)} already exists")
    notes = {} if args.final_test else read_notes()
    records = load_jsonl(split)
    subprocess.run([sys.executable, "-m", "hs.index"], cwd=ROOT, check=True)
    predictions = generate_predictions(records, random.Random(SEED))
    folder.mkdir(parents=True)
    snapshot_hs(folder)
    output = folder / f"{split.stem}_predictions.jsonl"
    save_jsonl(predictions, output)
    hard = run_hard_tests(output, split, TRAIN)
    (folder / "regression.json").write_text(json.dumps(hard, indent=2))
    metrics = evaluate(split, output, final=args.final_test)
    (folder / f"{split.stem}_metrics.json").write_text(json.dumps(metrics, indent=2))
    if args.final_test:
        print(f"Held-out results saved to {folder}")
    else:
        record_trial(folder, hard, metrics, records, predictions, notes)
    if not hard["all_passed"] or "error" in metrics:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
