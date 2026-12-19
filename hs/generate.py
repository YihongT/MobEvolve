from __future__ import annotations

import argparse
import random
from pathlib import Path

from frozen.common import load_jsonl, save_jsonl
from hs.m0_travelflag import decide_travel
from hs.m1_marginal import sample_diary_marginal
from hs.m2_markov import sample_diary_markov
from hs.m3_template import sample_diary_template
from hs.m4_repair import repair
from hs.m5_adapt import adapt_template

INDEX_DIR = Path(__file__).resolve().parent / "index_artifacts"


SAMPLER = "template_adapt"


def generate_one(persona, rng):
    traveled = decide_travel(persona, rng, INDEX_DIR)
    if not traveled:
        return ["Home"] * 24
    if SAMPLER == "marginal":
        d = sample_diary_marginal(persona, rng, INDEX_DIR)
    elif SAMPLER == "markov":
        d = sample_diary_markov(persona, rng, INDEX_DIR)
    else:
        d = sample_diary_template(persona, rng, INDEX_DIR)
        if SAMPLER == "template_adapt":
            d = adapt_template(d, persona, rng, INDEX_DIR)
    return repair(d, persona, traveled)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="JSON Lines file containing IDs and personas")
    ap.add_argument("--output", required=True, help="jsonl path for predicted diaries")
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    records = load_jsonl(args.input)
    preds = []
    for r in records:
        d = generate_one(r["persona"], rng)
        preds.append({"person_id": r["person_id"], "diary": d})
    save_jsonl(preds, args.output)
    print(f"  wrote {len(preds)} predictions -> {args.output}")


if __name__ == "__main__":
    main()
