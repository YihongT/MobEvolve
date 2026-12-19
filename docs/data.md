# Working with local data

No survey records are distributed here. Obtain permission from the relevant data provider before using restricted material. Use `python3 demo.py` for an offline example with fictional inputs.

Place UTF-8 JSON Lines files in `frozen/data/`. Use disjoint training, validation and test splits. Keep the test split separate until final evaluation.

| Field | Type | Meaning |
|---|---|---|
| `person_id` | string | Unique local key for one diary. Use a pseudonymous ID. |
| `persona` | object | Input features available at generation time. |
| `makes_trip` | boolean | Observed trip participation, required for fitting the training index. |
| `diary` | array | Exactly 24 labels from midnight onward, one per hour. |

Use `Home`, `Work`, `School`, `Others` or `Travel`. Each slot covers the hour starting at its index. For a minute-level source, use the most frequent activity within that hour.

The [synthetic generator](../demo.py) shows complete examples. Persona fields include `age` (e.g. `35-39 yrs old`), `employment` (e.g. `Employed Full-time`), `fixed_workplace`, `day_of_week` (`Mon` to `Sun`) and `mobility` (`Yes` or `No`). See [reporting groups](../frozen/common.py), [generator groups](../hs/segment.py) and [optional retrieval features](../hs/m3_template.py) for exact encodings. Ensure there are trip makers in the training split. Segments with fewer than 30 validation records are excluded from worst-group metrics.

- `train.jsonl` is used for fitting. Include all four fields.
- `val.jsonl` and `test.jsonl` require `person_id`, `persona` and `diary` for evaluation.
- For generation alone, supply only `person_id` and `persona` in a separate input.

```bash
python3 -m hs.index
python3 -m hs.generate --input frozen/data/queries.jsonl --output predictions.jsonl --seed 2026
```

**Handle all derived files as sensitive.** The index includes training templates. Predictions may reuse training routines. Diagnostics can include observed records. Keep `hs/index_artifacts/`, `runs/`, `held_out/`, reports, prompts generated at runtime and trial history private. Review staged files before any push. Only use agent-assisted evolution when the data terms permit that processing.
