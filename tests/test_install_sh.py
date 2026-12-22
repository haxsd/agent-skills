"""install.sh regression in disposable HOME directories; never touches user installs."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "install.sh"
BASH = shutil.which("bash")


@unittest.skipUnless(os.name == "posix" and BASH, "POSIX with bash required")
class InstallShTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="install-sh-test-")
        self.base = Path(self.temporary.name).resolve()
        self.repo, self.home, self.external = self.base / "repo", self.base / "home", self.base / "external"
        for path in (self.repo, self.home, self.external):
            path.mkdir()
        shutil.copyfile(SOURCE, self.repo / "install.sh")
        (self.repo / "shared").mkdir()
        (self.repo / "shared/rules.md").write_text("shared")
        names = ["example", "token-efficient-workflow", "xlsx", "codex-only"]
        for name in names:
            (self.repo / "skills" / name).mkdir(parents=True)
            (self.repo / "skills" / name / "SKILL.md").write_text("fixture")
        (self.external / "SKILL.md").write_text("external fixture")
        skills = [{"name": n, "defaultTargets": ["codex" if n == "codex-only" else "agents"]} for n in names]
        (self.repo / "manifest.json").write_text(json.dumps({"presets": {"core": ["example", "external-fixture"]}, "skills": skills}))
        self.dependency = self.base / "dependency"
        self.dependency.mkdir()
        (self.repo / "external.json").write_text(json.dumps([
            {"name": "external-fixture", "path": "%INSTALL_TEST_EXTERNAL%", "targets": ["agents"]},
            {"name": "dep-fixture", "path": "%INSTALL_TEST_DEP%", "link": False, "usedBy": ["example"],
             "repository": "https://example.invalid/dep.git"}]))
        self.environment = os.environ | {"HOME": str(self.home), "INSTALL_TEST_EXTERNAL": str(self.external),
                                         "INSTALL_TEST_DEP": str(self.dependency)}

    def tearDown(self):
        self.temporary.cleanup()

    def run_installer(self, *args, expected=0):
        result = subprocess.run([BASH, str(self.repo / "install.sh"), *args], env=self.environment,
                                text=True, encoding="utf-8", errors="replace", capture_output=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def link(self, platform, name):
        return self.home / f".{platform}/skills" / name

    def assertLinked(self, path, source):
        self.assertTrue(path.is_symlink(), path)
        self.assertEqual(path.resolve(), source.resolve())

    def test_default_installs_core_to_universal_targets_and_is_idempotent(self):
        self.run_installer()
        for platform in ("agents", "cursor", "devin", "claude"):
            self.assertLinked(self.link(platform, "example"), self.repo / "skills/example")
        self.assertLinked(self.link("agents", "external-fixture"), self.external)
        self.assertFalse(self.link("agents", "xlsx").exists())
        self.assertFalse((self.home / ".codex").exists())
        self.assertFalse((self.home / "tools/shared").exists())
        self.assertIn("已就位", self.run_installer())
        self.assertEqual(list(self.home.rglob("*.backup-*")), [])

    def test_preset_all_respects_default_targets_and_links_shared(self):
        self.run_installer("--preset", "all")
        self.assertLinked(self.link("codex", "codex-only"), self.repo / "skills/codex-only")
        self.assertFalse(self.link("agents", "codex-only").exists())
        self.assertLinked(self.link("claude", "xlsx"), self.repo / "skills/xlsx")
        self.assertLinked(self.home / "tools/shared", self.repo / "shared")

    def test_only_and_explicit_target(self):
        self.run_installer("--only", "xlsx", "--target", "codex")
        self.assertLinked(self.link("codex", "xlsx"), self.repo / "skills/xlsx")
        self.assertLinked(self.home / "tools/shared", self.repo / "shared")
        self.assertFalse((self.home / ".agents").exists())

    def test_unknown_names_conflicts_and_dry_run_do_not_mutate(self):
        self.run_installer("--only", "typo", expected=1)
        self.run_installer("--preset", "typo", expected=1)
        self.run_installer("--preset", "core", "--only", "example", expected=1)
        self.run_installer("--dry-run")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_real_directory_backup_and_uninstall_preserve_contents(self):
        target = self.link("claude", "example")
        target.mkdir(parents=True)
        (target / "user.txt").write_text("user content")
        self.run_installer("--only", "example", "--target", "claude")
        backups = list((self.home / ".claude").glob("skills.backup-*"))
        self.assertEqual(len(backups), 1)
        self.assertEqual((backups[0] / "example/user.txt").read_text(), "user content")
        self.assertLinked(target, self.repo / "skills/example")
        self.run_installer("--uninstall")
        self.assertFalse(target.exists() or target.is_symlink())
        self.assertTrue((self.repo / "skills/example/SKILL.md").exists())
        self.assertTrue((backups[0] / "example/user.txt").exists())

    def test_uninstall_removes_only_own_links_everywhere(self):
        self.run_installer("--only", "xlsx,external-fixture", "--target", "codex")
        foreign = self.link("codex", "foreign")
        foreign.symlink_to(self.external)
        self.run_installer("--uninstall")
        self.assertFalse(self.link("codex", "xlsx").is_symlink())
        self.assertFalse(self.link("codex", "external-fixture").is_symlink())
        self.assertFalse((self.home / "tools/shared").is_symlink())
        self.assertTrue(foreign.is_symlink())
        self.assertTrue((self.external / "SKILL.md").exists())

    def test_foreign_link_replaced_and_orphan_cleaned(self):
        dst = self.link("agents", "example")
        dst.parent.mkdir(parents=True)
        dst.symlink_to(self.external)
        orphan = self.link("agents", "gone")
        orphan.symlink_to(self.repo / "skills/gone")
        self.run_installer("--only", "example", "--target", "agents")
        self.assertLinked(dst, self.repo / "skills/example")
        self.assertFalse(orphan.is_symlink())
        self.assertTrue((self.external / "SKILL.md").exists())

    def test_missing_external_is_reported_and_skipped(self):
        self.environment["INSTALL_TEST_EXTERNAL"] = str(self.base / "absent")
        out = self.run_installer()
        self.assertIn("源不存在", out)
        self.assertFalse(self.link("agents", "external-fixture").exists())

    def test_dependency_is_never_linked_and_old_links_are_removed(self):
        old = self.link("claude", "dep-fixture")
        old.parent.mkdir(parents=True)
        old.symlink_to(self.dependency)
        real = self.link("cursor", "dep-fixture")
        real.mkdir(parents=True)
        out = self.run_installer()
        self.assertFalse(old.is_symlink())
        self.assertTrue(real.is_dir() and not real.is_symlink())
        self.assertFalse(self.link("agents", "dep-fixture").exists())
        self.assertIn("源已就位", out)
        self.assertTrue(self.dependency.is_dir())

    def test_missing_dependency_prints_clone_hint_only_when_user_in_scope(self):
        shutil.rmtree(self.dependency)
        self.assertIn("git clone https://example.invalid/dep.git", self.run_installer())
        self.assertNotIn("dep-fixture", self.run_installer("--only", "xlsx"))

    def test_uninstall_removes_old_dependency_links(self):
        old = self.link("agents", "dep-fixture")
        old.parent.mkdir(parents=True)
        old.symlink_to(self.dependency)
        self.run_installer("--uninstall")
        self.assertFalse(old.is_symlink())
        self.assertTrue(self.dependency.is_dir())

    def test_no_bare_variable_before_non_ascii(self):
        # macOS 的 bash 3.2 会把紧跟的中文字节当成变量名的一部分，set -u 下直接报错。
        import re
        hits = [line for line in SOURCE.read_text(encoding="utf-8").splitlines()
                if re.search(r"\$[A-Za-z_][A-Za-z0-9_]*[^\x00-\x7f]", line)]
        self.assertEqual(hits, [])

    def test_list_shows_presets(self):
        out = self.run_installer("--list")
        self.assertIn("preset core（2）", out)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_external_local_json_overrides_source_path(self):
        override = self.base / "external-override"
        override.mkdir()
        (override / "SKILL.md").write_text("override fixture")
        (self.repo / "external.local.json").write_text(json.dumps([
            {"name": "external-fixture", "path": str(override), "targets": ["codex"]}]))
        self.run_installer("--only", "external-fixture", "--target", "codex")
        self.assertLinked(self.link("codex", "external-fixture"), override)

    def test_target_dir_install_uninstall_and_conflict(self):
        custom = self.base / "custom-host-skills"
        self.run_installer("--only", "example", "--target-dir", str(custom), "--target", "codex", expected=2)
        self.run_installer("--only", "example", "--target-dir", str(custom))
        self.assertLinked(custom / "example", self.repo / "skills/example")
        self.assertFalse((self.home / ".agents").exists())
        self.run_installer("--only", "example", "--target-dir", str(custom), "--uninstall")
        self.assertFalse((custom / "example").is_symlink())
        self.assertTrue((self.repo / "skills/example/SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
