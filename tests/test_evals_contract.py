"""Contract check for all skills/*/evals/cases.json files."""

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SkillEvalsContractTests(unittest.TestCase):
    def test_all_eval_cases_follow_schema_contract(self):
        case_files = sorted((ROOT / "skills").glob("*/evals/cases.json"))
        self.assertGreaterEqual(len(case_files), 10)
        for path in case_files:
            skill_dir = path.parents[1]
            with self.subTest(skill=skill_dir.name):
                self.assertTrue((skill_dir / "EVAL.md").is_file(), f"Missing EVAL.md in {skill_dir.name}")
                data = json.loads(path.read_text(encoding="utf-8-sig"))
                self.assertEqual(1, data.get("schemaVersion"))
                if "skill" in data:
                    self.assertEqual(skill_dir.name, data.get("skill"))
                cases = data.get("cases")
                self.assertIsInstance(cases, list)
                self.assertGreaterEqual(len(cases), 2)
                ids = []
                for case in cases:
                    cid = case.get("id")
                    self.assertIsInstance(cid, str)
                    self.assertTrue(cid.strip())
                    ids.append(cid)
                    prompt = case.get("prompt") if "prompt" in case else case.get("task")
                    self.assertIsInstance(prompt, str)
                    self.assertTrue(prompt.strip())
                    checks = case.get("checks") if "checks" in case else case.get("must")
                    self.assertIsInstance(checks, list)
                    self.assertGreaterEqual(len(checks), 1)
                    for item in checks:
                        self.assertIsInstance(item, str)
                        self.assertTrue(item.strip())
                self.assertEqual(len(ids), len(set(ids)), f"Duplicate case id in {path}")


if __name__ == "__main__":
    unittest.main()
