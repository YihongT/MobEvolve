from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TRIALS = ROOT / "trials.jsonl"
REPORTS = ROOT / "reports"


def load_trials():
    if not TRIALS.exists():
        return []
    return [json.loads(line) for line in TRIALS.read_text().splitlines() if line.strip()]


def fmt_row(t):
    m = t["main_metrics"]
    if not m:
        return f"{t['run_id']}: {t['accept_reason']}"
    return (
        f"{t['run_id']:25s} | parent={str(t.get('parent_run')):15s} | "
        f"comp={t['composite']:.4f} | "
        f"jsd_mean={m['slot_marginal_jsd_mean']:.4f} | "
        f"jsd_max={m['slot_marginal_jsd_max']:.4f} | "
        f"acc={m['slot_accuracy']:.3f} | "
        f"f1={m['weighted_f1']:.3f} | "
        f"nh_rec={m['nonhome_recall']:.3f} | "
        f"seg_max={m['per_seg_jsd_mean_max']:.3f} | "
        f"hard={'OK' if t['hard_passed'] else 'FAIL'} | "
        f"accepted={'+' if t['accepted'] else '-'}"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", action="store_true")
    args = ap.parse_args()

    trials = load_trials()
    print(f"Total runs: {len(trials)}\n")
    print(f"{'run_id':25s} | {'parent':22s} | metrics ...")
    print("-" * 200)
    best = None
    for t in trials:
        print(fmt_row(t))
        if t["accepted"] and (best is None or t["composite"] < best["composite"]):
            best = t
    if best:
        print("-" * 200)
        print(f"BEST accepted run: {best['run_id']}  composite={best['composite']:.4f}")

    if args.text:
        return

    REPORTS.mkdir(exist_ok=True)
    with open(REPORTS / "table.md", "w") as f:
        f.write("# MobEvolve evolution rounds\n\n")
        f.write(
            "| run_id | parent | composite | jsd_mean | jsd_max | slot_acc | "
            "weighted_f1 | nonhome_recall | seg_jsd_max | seg_acc_min | "
            "hard | accepted |\n"
        )
        f.write("|---|---|---|---|---|---|---|---|---|---|---|---|\n")
        for t in trials:
            m = t["main_metrics"]
            if not m:
                continue
            f.write(
                f"| {t['run_id']} | {t.get('parent_run', '')} | "
                f"{t['composite']:.4f} | "
                f"{m['slot_marginal_jsd_mean']:.4f} | "
                f"{m['slot_marginal_jsd_max']:.4f} | "
                f"{m['slot_accuracy']:.4f} | "
                f"{m['weighted_f1']:.4f} | "
                f"{m['nonhome_recall']:.4f} | "
                f"{m['per_seg_jsd_mean_max']:.4f} | "
                f"{m['per_seg_slot_acc_min']:.4f} | "
                f"{'✓' if t['hard_passed'] else '✗'} | "
                f"{'✓' if t['accepted'] else ''} |\n"
            )
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        x = list(range(len(trials)))
        scores = [t["composite"] for t in trials]
        labels = [t["run_id"] for t in trials]
        accepted = [t["accepted"] for t in trials]
        plt.figure(figsize=(max(6, 0.6 * len(trials)), 4))
        for i, (s, a) in enumerate(zip(scores, accepted)):
            if s is None:
                continue
            plt.scatter(i, s, color=("#2c7fb8" if a else "#cccccc"), s=80)
            plt.annotate(labels[i], (i, s), fontsize=7, rotation=30, ha="left")
        plt.plot(x, scores, color="#fd8d3c", lw=1, alpha=0.5)
        plt.xlabel("Round")
        plt.ylabel("Composite (lower = better)")
        plt.title("MobEvolve evolution progress")
        plt.tight_layout()
        plt.savefig(REPORTS / "curve.png", dpi=140)
        plt.close()
        print(f"\nReports written to {REPORTS}")
    except Exception as e:
        print(f"(skip plot: {e})")


if __name__ == "__main__":
    main()
