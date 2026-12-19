import copy
import tempfile
import unittest
from pathlib import Path

from demo import synthetic_records
from frozen.common import persona_segment, save_jsonl
from frozen.evaluate import _jsd, evaluate
from tests.regression import t1_length, t2_valid_activities, t4_stayhome_consistency


class MetricTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.reference = Path(temp.name) / "reference.jsonl"
        self.generated = Path(temp.name) / "generated.jsonl"
        self.rows = list(synthetic_records("check", 14))
        save_jsonl(self.rows, self.reference)

    def test_perfect_alignment_in_any_order(self):
        save_jsonl(reversed(self.rows), self.generated)
        m = evaluate(self.reference, self.generated, final=True)
        self.assertEqual(m["overall"], 0)
        self.assertEqual(len(m["behavior_terms"]), 17)
        self.assertEqual(m["n_segments_eval"], 3)

    def test_scores_and_subgroups(self):
        pred = [{"person_id": r["person_id"], "diary": ["Home"] * 24} for r in self.rows]
        save_jsonl(pred, self.generated)
        m = evaluate(self.reference, self.generated)
        self.assertNotIn("behavior", m)
        self.assertAlmostEqual(m["individual"], 2 - m["slot_accuracy"] - m["weighted_f1"])
        expected = (
            m["slot_marginal_jsd_mean"]
            + 2 * m["slot_marginal_jsd_max"]
            + m["activity_share_jsd"]
            + 1.5 * m["pair_transition_jsd"]
            + 2 * m["per_seg_jsd_mean_max"]
        )
        self.assertAlmostEqual(m["composite"], m["individual"] + expected)
        test = evaluate(self.reference, self.generated, final=True)
        self.assertAlmostEqual(
            test["overall"], m["composite"] + sum(test["behavior_terms"].values())
        )
        self.assertGreater(test["behavior_terms"]["student_school"], 0)
        self.assertGreater(test["behavior_terms"]["nonwork_max_others_run"], 0)
        self.assertGreater(test["behavior_terms"]["employed_travel"], 0)
        self.assertAlmostEqual(_jsd({"Home": 1}, {"Work": 1}), 1)

    def test_invalid_ids_and_labels(self):
        for rows in ([], self.rows[:-1], self.rows + [self.rows[0]]):
            save_jsonl(rows, self.generated)
            with self.assertRaises(ValueError):
                evaluate(self.reference, self.generated)
        broken = copy.deepcopy(self.rows)
        broken[0]["diary"] = [["bad"]]
        save_jsonl(broken, self.generated)
        self.assertEqual(evaluate(self.reference, self.generated)["n_invalid"], 1)
        self.assertFalse(t1_length(broken)["passed"])
        self.assertFalse(t2_valid_activities(broken)["passed"])
        self.assertFalse(
            t4_stayhome_consistency(
                [{"person_id": 1, "diary": ["Work"] * 24}],
                [{"person_id": 1, "persona": {"mobility": "No"}}],
            )["passed"]
        )

    def test_student_on_thursday(self):
        for day in ("Thu", "Thur"):
            self.assertEqual(
                persona_segment({"employment": "Full time student", "day_of_week": day})[1:],
                ("Student", "WD"),
            )
