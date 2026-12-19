# Running an experiment

Use a fresh workspace for each dataset or scoring protocol. A trial log belongs to one experiment.

## Synthetic demo

From the repository root, use a new output directory to keep the generated splits, predictions and reports.

```bash
python3 demo.py --output demo-output
python3 demo-output/report.py --text
python3 -m unittest -v
```

The last command runs the offline test suite. For the remaining steps, work inside `demo-output/` or use a fresh checkout with [authorized data](data.md).

## From the paper to the code

Figure 4 names the editable **heuristic system** [`hs/`](../hs/) and the fixed task definitions and evaluator [`frozen/`](../frozen/). Only the generator changes during evolution.

| Decision in Figure 2 | What the generator does | Implementation |
| --- | --- | --- |
| Travel participation | Sample whether the person leaves home | [Participation](../hs/m0_travelflag.py) |
| Mobility retrieval | Select a routine from similar training personas | [Retrieval](../hs/m3_template.py) |
| Individual adaptation | Adjust hourly activities with marginal and transition probabilities | [Adaptation](../hs/m5_adapt.py) |
| Behavioral refinement | Apply explicit rules to the resulting schedule | [Refinement](../hs/m4_repair.py) |

The [generator](../hs/generate.py) connects these decisions. The [index builder](../hs/index.py) fits the reference statistics using training records only.

## Validation

Prepare the [input files](data.md) and evaluate the current generator.

```bash
python3 evolve.py --run-id 000_baseline
python3 report.py --text
```

Each run rebuilds the training index. [The rollout](../evolve.py) and [standalone generator](../hs/generate.py) both default to seed `2026` so successive rule changes can be compared under the same sampling conditions. The [regression checks](../tests/regression.py) verify diary length, activity labels and the stay-home constraint. The [evaluator](../frozen/evaluate.py) scores the generated trip chains and the rollout records errors by hour, transition and population group.

Inspect `runs/000_baseline/val_metrics.json`, `val_failures.json` and `regression.json`. The other files record the generator snapshot, source diff, proposal notes and decision. The first valid run establishes a baseline. The released generator already incorporates evolved rules, so this baseline can differ from round zero in the paper.

For a manual trial, edit one Python module in `hs/` and call `python3 evolve.py` once. Manual evaluation preserves your working files, including rejected edits. Restore the desired accepted snapshot before the next proposal or final evaluation. `python3 report.py` writes a Markdown table and optionally a plot when Matplotlib is installed.

## Optional coding agent

Use Bash and a configured Codex CLI in an isolated environment. Use synthetic inputs or materials explicitly cleared for processing by the configured agent. The automation executes proposed Python locally. Validation reports can contain individual examples. Keep restricted records, credentials and test files outside the agent environment.

```bash
bash run_loop.sh --max 1
```

The agent receives the last accepted generator, the trial history, the latest validation failure report, a diff and the [proposal instructions](../prompts/round.md) in a temporary directory. The orchestrator requires a change to exactly one existing module and proposal notes. It evaluates the proposed source once, logs the outcome and restores the parent on rejection. A runtime error stops the loop for inspection. The offline tests replace the agent with a local stub.

## Scoring

The following quantities correspond to Appendix C.1. All errors are lower-is-better. Jensen–Shannon divergence (JSD) uses base-2 logarithms.

| Output key | Definition |
|---|---|
| `individual` | Slot error plus support-weighted F1 error, Eq. 11 |
| `distribution` | Mean hourly JSD + 2 × maximum hourly JSD + activity-share JSD + 1.5 × transition JSD + 2 × worst eligible segment JSD, Eq. 12 |
| `composite` | Individual + distribution, used to select rules on validation |
| `behavior` | Sum of the 17 [behavioral JSD terms](../frozen/behavior.py) in Eq. 13 when all three groups are present |
| `overall` | Individual + distribution + behavior on the test split, Eq. 7 |

Non-home recall and minimum segment accuracy are diagnostic only. The segment threshold is 30 reference diaries. If no segment qualifies, its JSD term contributes zero. Absent employment groups contribute no behavior terms. See `behavior_terms` for the actual inventory. A histogram with no changed transitions uses the uniform distribution over the 20 possible changes.

The acceptance policy in this release permits ties and rejects higher validation errors. A negative participation decision produces an all-Home diary. These choices follow the running-best selection and stay-home branch illustrated in Figures 3 and 2. They differ from the earlier development scripts, which allowed a 1% tolerance and included fallback work or school schedules.

## Final test

With the selected source in `hs/`, supply the held-out split and run

```bash
python3 evolve.py --final-test --run-id selected
```

Results are saved under `held_out/selected/`. This command does not update `trials.jsonl` or `NEXT_ROUND.md`. The fictional demo can exercise this path. Its scores have no benchmark interpretation.
