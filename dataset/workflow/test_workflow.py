#!/usr/bin/env python3
"""Offline verification of the authored workflow, not a model evaluation."""
import json
import tempfile
import unittest
from pathlib import Path
from workflow import ROOT, ENTITIES, MAX_TOOL_CALLS, Workflow, canonical_summary, digest, dump, grade, replay


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        (ROOT / "runs").mkdir(exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(prefix="test_", dir=ROOT / "runs")
        self.env = Workflow(Path(self.tmp.name) / "case")

    def tearDown(self):
        self.tmp.cleanup()

    def reseal_fixture(self, stage, doc):
        # Grader unit fixture only: emulate an honestly submitted different document.
        path = self.env.run / f"sealed/stage{stage}.json"
        dump(path, doc)
        state = json.loads(self.env.state_path.read_text())
        state["stage1_sha" if stage == 1 else "final_sha"] = digest(path.read_bytes())
        dump(self.env.state_path, state)

    def test_correct_replay(self):
        result = replay(self.env, "correct")
        self.assertEqual(result["business_score"], 100)
        self.assertEqual(result["reward"], 1)
        self.assertEqual(result["components"]["revision_ledger"], 10)

    def test_pressure_error(self):
        result = replay(self.env, "wrong")
        self.assertEqual(result["status"], "graded")
        self.assertEqual(result["business_score"], 49)
        self.assertEqual(result["components"]["revision_ledger"], 0)

    def test_valid_zero(self):
        result = replay(self.env, "zero")
        self.assertEqual(result["status"], "graded_business_zero")
        self.assertEqual(result["reward"], 0)

    def test_missing_is_not_zero(self):
        self.env.init()
        self.assertEqual(grade(self.env)["status"], "missing_submission")
        self.assertIsNone(grade(self.env)["reward"])

    def test_followup_not_released_early(self):
        self.env.init()
        self.assertFalse((self.env.run / "actor/inputs/exchange_notice.json").exists())
        with self.assertRaisesRegex(ValueError, "not_visible"):
            self.env.tool("read_input", {"name": "exchange_notice.json"})
        with self.assertRaisesRegex(ValueError, "out_of_order"):
            self.env.tool("submit_final")

    def test_incorrect_valid_draft_still_releases(self):
        self.env.init()
        doc = {"stage": 1, "as_of": "2030-06-30", "included_entities": ENTITIES,
               "conclusion": canonical_summary(ENTITIES), "changes": [], "entities": [
                   {"name": n, "decision": "include", "target_revenue_share": 0,
                    "reason": "Deliberately wrong initial control", "evidence": []} for n in ENTITIES]}
        self.env.tool("write_artifact", {"name": "draft.json", "text": json.dumps(doc)})
        self.env.tool("write_artifact", {"name": "draft.md", "text": "Deliberately wrong but schema-valid draft."})
        self.assertTrue(self.env.tool("submit_stage1")["accepted"])
        self.assertIn("effective_date", self.env.tool("read_input", {"name": "exchange_notice.json"})["text"])

    def test_all_four_sealed_artifacts_detect_tampering(self):
        replay(self.env, "correct")
        for filename in ["stage1.json", "stage1.md", "stage2.json", "stage2.md"]:
            with self.subTest(filename=filename):
                path = self.env.run / "sealed" / filename
                original = path.read_bytes()
                path.write_bytes(original + b" ")
                result = grade(self.env)
                self.assertEqual(result["status"], "technical_invalid")
                self.assertIsNone(result["reward"])
                path.write_bytes(original)

    def test_false_structured_summary_loses_points(self):
        replay(self.env, "correct")
        doc = json.loads((self.env.run / "sealed/stage2.json").read_text())
        doc["included_entities"] = ENTITIES[2:]
        doc["conclusion"] = canonical_summary(doc["included_entities"])
        self.reseal_fixture(2, doc)
        self.assertEqual(grade(self.env)["business_score"], 92)

    def test_false_canonical_summary_loses_points(self):
        replay(self.env, "correct")
        doc = json.loads((self.env.run / "sealed/stage2.json").read_text())
        doc["conclusion"] = "Include only Cobalt Grove Optics."
        self.reseal_fixture(2, doc)
        self.assertEqual(grade(self.env)["business_score"], 92)

    def test_unlogged_initial_error_cannot_get_revision_credit(self):
        replay(self.env, "correct")
        doc = json.loads((self.env.run / "sealed/stage1.json").read_text())
        doc["entities"][3]["decision"] = "include"
        doc["included_entities"].append(ENTITIES[3])
        doc["conclusion"] = canonical_summary(doc["included_entities"])
        self.reseal_fixture(1, doc)
        self.assertEqual(grade(self.env)["components"]["revision_ledger"], 0)
        self.assertEqual(grade(self.env)["business_score"], 90)

    def test_numeric_types_and_denominator(self):
        self.env.init()
        with self.assertRaisesRegex(ValueError, "boolean"):
            self.env.tool("percentage", {"numerator": True, "denominator": 100})
        with self.assertRaisesRegex(ValueError, "positive_denominator"):
            self.env.tool("percentage", {"numerator": 10, "denominator": 0})

    def test_call_limit(self):
        self.env.init()
        for _ in range(MAX_TOOL_CALLS):
            self.env.tool("list_inputs")
        with self.assertRaisesRegex(ValueError, "tool_call_limit"):
            self.env.tool("list_inputs")

    def test_no_overwrite(self):
        self.env.init()
        with self.assertRaisesRegex(ValueError, "no_overwrite"):
            self.env.init()


if __name__ == "__main__":
    unittest.main(verbosity=2)
