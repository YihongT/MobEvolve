# Evolution constraints

- Only modify one existing Python file in hs/ and write CURRENT_NOTES.json.
- Keep the task, evaluator, tests, run history and acceptance rule fixed.
- Do not open raw data, index artifacts, predictions or held-out test outputs.
  Use only the validation diagnostics referenced in NEXT_ROUND.md, prior
  validation history and source code. Never include person-level data in notes.
- Use training statistics through the existing index interfaces. Never use
  person identifiers, validation answers or test data as features.
- Preserve the generate_one(persona, rng) interface and the supplied random
  generator. Produce exactly 24 valid labels. If mobility is "No", all
  labels must be Home.
- Do not install packages, access the network, run evaluation, commit or push.
  The caller evaluates your proposal once after you exit.
