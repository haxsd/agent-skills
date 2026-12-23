"""Offline tests for skills/agent-evals/scripts/check_trigger_overlap.py."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "agent-evals" / "scripts" / "check_trigger_overlap.py"
SPEC = importlib.util.spec_from_file_location("trigger_overlap", SCRIPT)
overlap = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(overlap)


class TriggerOverlapTests(unittest.TestCase):
    def _make_fixture(self, root: Path) -> Path:
        skills = root / "skills"
        skills.mkdir()
        fixtures = {
            "alpha": "---\nname: alpha\ndescription: 数据库零停机迁移 schema 锁表回填指南\n---\n# alpha\n",
            "beta": "---\nname: beta\ndescription: 数据库零停机迁移 schema 锁表回滚指南\n---\n# beta\n",
            "gamma": "---\nname: gamma\ndescription: 网页视觉排版色彩字体搭配\n---\n# gamma\n",
        }
        for name, content in fixtures.items():
            d = skills / name
            d.mkdir()
            (d / "SKILL.md").write_text(content, encoding="utf-8", newline="\n")
        return skills

    def test_detects_high_overlap_pair(self):
        with tempfile.TemporaryDirectory() as raw:
            skills = self._make_fixture(Path(raw))
            report = overlap.analyze_overlaps(skills, threshold=0.15, top=10)
            self.assertEqual(3, report["count"])
            pairs = {(p["a"], p["b"]): p for p in report["pairs"]}
            self.assertIn(("alpha", "beta"), pairs)
            self.assertGreater(pairs[("alpha", "beta")]["jaccard"], 0.3)
            self.assertNotIn(("alpha", "gamma"), pairs)
            self.assertNotIn(("beta", "gamma"), pairs)

    def test_fail_above_gate_exit_code(self):
        with tempfile.TemporaryDirectory() as raw:
            skills = self._make_fixture(Path(raw))
            out = io.StringIO()
            err = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code_strict = overlap.main([
                    "--skills-dir", str(skills), "--threshold", "0.15", "--fail-above", "0.2"
                ])
                code_loose = overlap.main([
                    "--skills-dir", str(skills), "--threshold", "0.15", "--fail-above", "0.99"
                ])
            self.assertEqual(1, code_strict)
            self.assertEqual(0, code_loose)
            self.assertIn("exceeds", err.getvalue())

    def test_real_repository_json_output(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = overlap.main(["--top", "5", "--json"])
        self.assertEqual(0, code)
        payload = json.loads(out.getvalue())
        self.assertGreaterEqual(payload["count"], 55)
        self.assertIn("pairs", payload)
        self.assertLessEqual(len(payload["pairs"]), 5)


if __name__ == "__main__":
    unittest.main()
