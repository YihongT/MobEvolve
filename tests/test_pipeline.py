import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import demo
from frozen.common import load_jsonl, validate_diary


class PipelineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        demo.prepare(self.folder)

    def evaluate(self, *args):
        result = subprocess.run(
            [sys.executable, "evolve.py", *args], cwd=self.folder, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_participation_and_cli(self):
        from unittest.mock import patch

        from hs.generate import generate_one

        with patch("hs.generate.decide_travel", return_value=False):
            for r in demo.synthetic_records("check", 33):
                self.assertEqual(generate_one(r["persona"], None), ["Home"] * 24)
        self.evaluate("--run-id", "validation")
        subprocess.run(
            [
                sys.executable,
                "-m",
                "hs.generate",
                "--input",
                "frozen/data/val.jsonl",
                "--output",
                "output.jsonl",
            ],
            cwd=self.folder,
            check=True,
            capture_output=True,
        )
        pred = load_jsonl(self.folder / "output.jsonl")
        run = load_jsonl(self.folder / "runs/validation/val_predictions.jsonl")
        self.assertEqual(pred, [{"person_id": r["person_id"], "diary": r["diary"]} for r in run])

    def test_repeatability_and_constraints(self):
        self.evaluate("--run-id", "baseline")
        self.evaluate("--run-id", "candidate")
        first = self.folder / "runs/baseline"
        second = self.folder / "runs/candidate"
        rows = load_jsonl(first / "val_predictions.jsonl")
        self.assertEqual(rows, load_jsonl(second / "val_predictions.jsonl"))
        self.assertEqual(len(rows), 240)
        self.assertTrue(all(validate_diary(r["diary"])[0] for r in rows))
        home = [r for r in rows if r["persona"]["mobility"] == "No"]
        self.assertTrue(home)
        self.assertTrue(all(r["diary"] == ["Home"] * 24 for r in home))
        self.assertTrue(any("Travel" in r["diary"] for r in rows))
        self.assertEqual(
            json.loads((second / "trial_meta.json").read_text())["parent_run"], "baseline"
        )

    def test_test_split_does_not_enter_memory(self):
        self.evaluate()
        memory = [self.folder / path for path in ("NEXT_ROUND.md", "trials.jsonl")]
        before = [p.read_bytes() for p in memory]
        self.evaluate("--final-test", "--run-id", "selected")
        self.assertTrue((self.folder / "held_out/selected/test_metrics.json").exists())
        self.assertEqual(before, [p.read_bytes() for p in memory])
        self.assertEqual(len(list((self.folder / "runs").iterdir())), 1)

    @unittest.skipUnless(shutil.which("bash"), "bash required")
    def test_loop_evaluates_once_per_proposal(self):
        self.evaluate()
        stub = self.folder / "codex"
        stub.write_text(
            '#!/bin/sh\ncat >/dev/null\necho AGENT_TEST=1 >> hs/generate.py\necho \'{"hypothesis":"smoke test"}\' > CURRENT_NOTES.json\n'
        )
        stub.chmod(0o755)
        env = dict(os.environ, PATH=str(self.folder) + os.pathsep + os.environ["PATH"])
        result = subprocess.run(
            ["bash", "run_loop.sh", "--max", "1"],
            env=env,
            cwd=self.folder,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        trials = load_jsonl(self.folder / "trials.jsonl")
        self.assertEqual(len(trials), 2)
        self.assertEqual(trials[-1]["codex"]["hypothesis"], "smoke test")
        generator = self.folder / "hs/generate.py"
        accepted = generator.read_bytes()
        stub.write_text(
            stub.read_text().replace(
                "echo AGENT_TEST=1",
                "echo 'def generate_one(persona,rng): return [\"Home\"]*24'",
            )
        )
        result = subprocess.run(
            ["bash", "run_loop.sh", "--max", "1"],
            env=env,
            cwd=self.folder,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(load_jsonl(self.folder / "trials.jsonl")[-1]["accepted"])
        self.assertEqual(generator.read_bytes(), accepted)


if __name__ == "__main__":
    unittest.main()
