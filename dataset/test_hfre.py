import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import hfre


class HfreTest(unittest.TestCase):
    def test_all_references_pass_and_constructed_negatives_fail(self):
        paths = sorted((hfre.ROOT / "learner" / "cases").glob("HFRE-*.json"))
        self.assertEqual(len(paths), 6)
        for path in paths:
            with self.subTest(case_id=path.stem):
                task = hfre.load_case(path.stem)
                judge = hfre.load_case(path.stem, judge=True)
                result = hfre.replay(task, judge)
                self.assertEqual(result["reference"]["reward"], 1)
                self.assertEqual(result["constructed_negative"]["reward"], 0)
                self.assertFalse(result["constructed_negative"]["checks"]["memo"]["decision"])

    def setUp(self):
        self.task = hfre.load_case("HFRE-001")
        self.judge = hfre.load_case("HFRE-001", judge=True)
        self.rubric = self.judge["rubric"]
        self.answer = copy.deepcopy(self.judge["reference"])

    def test_same_metrics_with_wrong_memo_fail(self):
        self.answer["memo"]["decision"] = "NO_RESERVE"
        result = hfre.score(self.task, self.rubric, self.answer)
        self.assertEqual(result["reward"], 0)
        self.assertTrue(all(all(checks.values()) for checks in result["checks"]["metrics"].values()))
        self.assertFalse(result["checks"]["memo"]["decision"])

    def test_counterfactual_rejects_correct_baseline_with_dummy_evidence(self):
        self.answer["metrics"]["clearance_nrv"]["expr"] = [
            "+",
            65,
            ["+", ["-", "clear_price", "clear_price"], ["-", "clear_completion", "clear_completion"]],
        ]
        result = hfre.score(self.task, self.rubric, self.answer)
        checks = result["checks"]["metrics"]["clearance_nrv"]
        self.assertTrue(checks["value"])
        self.assertTrue(checks["evidence"])
        self.assertTrue(checks["formula_sources"])
        self.assertFalse(checks["formula_recalculation"])
        self.assertEqual(result["reward"], 0)

    def test_equivalent_formula_and_reordered_evidence_pass(self):
        entry = self.answer["metrics"]["clearance_nrv"]
        entry["expr"] = ["+", "clear_price", ["*", -1, "clear_completion"]]
        entry["evidence"].reverse()
        self.assertEqual(hfre.score(self.task, self.rubric, self.answer)["reward"], 1)

    def test_unsupported_operation_and_duplicated_evidence_fail(self):
        entry = self.answer["metrics"]["clearance_nrv"]
        entry["expr"] = ["unknown_operation", "clear_price", "clear_completion"]
        entry["evidence"] = ["clear_price", "clear_price"]
        result = hfre.score(self.task, self.rubric, self.answer)
        self.assertEqual(result["reward"], 0)
        checks = result["checks"]["metrics"]["clearance_nrv"]
        self.assertFalse(checks["evidence"])
        self.assertFalse(checks["formula_sources"])

    def test_missing_submission_is_null_and_invalid_json_is_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "submission.json"
            result = hfre.grade_file(self.task, self.rubric, path)
            self.assertEqual(result["status"], "no_submission")
            self.assertIsNone(result["reward"])
            path.write_text('{"memo":{}, "memo":{}}', encoding="utf-8")
            result = hfre.grade_file(self.task, self.rubric, path)
            self.assertEqual(result["status"], "invalid_submission")
            self.assertEqual(result["reward"], 0)

    def test_learner_surface_runs_with_judge_directory_absent(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copyfile(hfre.ROOT / "hfre.py", root / "hfre.py")
            shutil.copytree(hfre.ROOT / "learner", root / "learner")
            command = [sys.executable, str(root / "hfre.py")]
            result = subprocess.check_output(command + ["observe", "HFRE-001"], text=True)
            actor_case = json.loads(result)
            self.assertIn("facts", actor_case)
            self.assertNotIn("value", actor_case["facts"]["clear_price"])
            self.assertFalse({"reference", "rubric", "negative"} & actor_case.keys())
            result = subprocess.check_output(command + ["read", "HFRE-001", "clear_price"], text=True)
            self.assertEqual(json.loads(result)["value"], "69")
            unavailable = subprocess.run(command + ["replay", "HFRE-001"], capture_output=True, check=False)
            self.assertEqual(unavailable.returncode, 2)


if __name__ == "__main__":
    unittest.main()
