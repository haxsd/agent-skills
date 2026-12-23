"""Offline tests for skills/skill-discovery/scripts/discover.py."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "skill-discovery" / "scripts" / "discover.py"
SPEC = importlib.util.spec_from_file_location("skill_discover", SCRIPT)
discover = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(discover)


class SkillDiscoveryTests(unittest.TestCase):
    def test_keyword_search_returns_pdf_toolkit(self):
        res = discover.search_catalog(ROOT, "pdf", limit=5)
        names = [item["name"] for item in res["results"]]
        self.assertIn("pdf-toolkit", names)
        self.assertNotIn("skill-discovery", names)
        self.assertTrue(all(item["state"] == "active" for item in res["results"]))

    def test_synonym_search_chinese_and_english(self):
        res_re = discover.search_catalog(ROOT, "逆向", limit=5)
        self.assertIn("reverse-skill", [item["name"] for item in res_re["results"]])
        res_ppt = discover.search_catalog(ROOT, "幻灯片", limit=5)
        self.assertIn("pptx", [item["name"] for item in res_ppt["results"]])
        res_ai = discover.search_catalog(ROOT, "去AI腔", limit=5)
        self.assertIn("work-humanizer", [item["name"] for item in res_ai["results"]])
        res_docker = discover.search_catalog(ROOT, "容器", limit=5)
        self.assertIn("docker-and-compose", [item["name"] for item in res_docker["results"]])
        res_mig = discover.search_catalog(ROOT, "迁移", limit=5)
        self.assertIn("database-migrations", [item["name"] for item in res_mig["results"]])
        res_rel = discover.search_catalog(ROOT, "发版", limit=5)
        self.assertIn("release-engineering", [item["name"] for item in res_rel["results"]])

    def test_excludes_archived_and_self(self):
        res = discover.search_catalog(ROOT, "brainstorming", limit=10)
        self.assertNotIn("brainstorming", [item["name"] for item in res["results"]])
        res_self = discover.search_catalog(ROOT, "skill-discovery", limit=10)
        self.assertNotIn("skill-discovery", [item["name"] for item in res_self["results"]])

    def test_category_filter_and_limit(self):
        res = discover.search_catalog(ROOT, "", category="documents", limit=2)
        self.assertEqual(2, len(res["results"]))
        self.assertEqual(5, res["totalMatches"])
        self.assertTrue(all(item["category"] == "documents" for item in res["results"]))

    def test_include_external_surfaces_link_false_metadata(self):
        res = discover.search_catalog(ROOT, "reverse-skills", include_external=True, limit=5)
        ext = [item for item in res["results"] if item["name"] == "reverse-skills"]
        self.assertEqual(1, len(ext))
        self.assertFalse(ext[0]["external"]["link"])
        self.assertIn("reverse-skill", ext[0]["external"]["usedBy"])

    def test_cli_list_categories_and_json(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = discover.main(["--list-categories", "--json"])
        self.assertEqual(0, code)
        payload = json.loads(out.getvalue())
        self.assertEqual(10, len(payload["categories"]))

        out2 = io.StringIO()
        with contextlib.redirect_stdout(out2):
            code2 = discover.main(["xlsx", "--json"])
        self.assertEqual(0, code2)
        payload2 = json.loads(out2.getvalue())
        self.assertEqual("xlsx", payload2["results"][0]["name"])
        self.assertTrue(Path(payload2["results"][0]["skillMdPath"]).is_file())


if __name__ == "__main__":
    unittest.main()
