"""Windows junction regression in disposable profiles; never touches user installs."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "install.ps1"
SHELL = os.environ.get("TEST_POWERSHELL")


@unittest.skipUnless(os.name == "nt" and SHELL and Path(SHELL).is_file(), "Windows with explicit TEST_POWERSHELL required")
class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="codex-installer-test-")
        self.base = Path(self.temporary.name).resolve()
        self.repo, self.profile, self.external = self.base / "repo", self.base / "profile", self.base / "external"
        for path in (self.repo, self.profile, self.external):
            path.mkdir()
        shutil.copyfile(SOURCE, self.repo / "install.ps1")
        (self.repo / "shared").mkdir()
        (self.repo / "shared/rules.md").write_text("shared")
        names = ["example", "token-efficient-workflow", "xlsx"]
        for name in names:
            (self.repo / "skills" / name).mkdir(parents=True)
            (self.repo / "skills" / name / "SKILL.md").write_text("fixture")
        (self.external / "SKILL.md").write_text("external fixture")
        (self.repo / "manifest.json").write_text(json.dumps({
            "presets": {"core": ["example"]},
            "skills": [{"name": n, "defaultTargets": ["codex"]} for n in names]}))
        self.dependency = self.base / "dependency"
        self.dependency.mkdir()
        (self.repo / "external.json").write_text(json.dumps([
            {"name": "external-fixture", "path": "%INSTALL_TEST_EXTERNAL%", "targets": ["agents"]},
            {"name": "dep-fixture", "path": "%INSTALL_TEST_DEP%", "link": False, "usedBy": ["example"],
             "repository": "https://example.invalid/dep.git"}]))
        self.environment = os.environ | {"USERPROFILE": str(self.profile), "INSTALL_TEST_EXTERNAL": str(self.external),
                                         "INSTALL_TEST_DEP": str(self.dependency)}

    def tearDown(self):
        # Remove junctions themselves, never recursively traverse their sources.
        for current, dirs, _ in os.walk(self.base, topdown=True, followlinks=False):
            for name in list(dirs):
                path = Path(current) / name
                if path.is_junction():
                    self.assertTrue(path.is_relative_to(self.base))
                    os.rmdir(path)
                    dirs.remove(name)
        self.temporary.cleanup()

    def run_installer(self, *args, expected=0):
        result = subprocess.run([SHELL, "-NoProfile", "-File", str(self.repo / "install.ps1"), *args],
                                env=self.environment, text=True, encoding="utf-8", capture_output=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_only_filters_external_and_shared_and_is_idempotent(self):
        self.run_installer("-Only", "example", "-Target", "codex")
        target = self.profile / ".codex/skills/example"
        self.assertEqual(target.resolve(), (self.repo / "skills/example").resolve())
        self.assertFalse((self.profile / "tools/shared").exists())
        self.assertFalse((self.profile / ".codex/skills/external-fixture").exists())
        self.run_installer("-Only", "example", "-Target", "codex")
        self.assertEqual(list(self.profile.rglob("*.backup-*")), [])

    def test_external_only_and_explicit_target(self):
        self.run_installer("-Only", "external-fixture", "-Target", "codex")
        target = self.profile / ".codex/skills/external-fixture"
        self.assertEqual(target.resolve(), self.external)
        self.assertFalse((self.profile / ".codex/skills/example").exists())
        self.assertFalse((self.profile / ".agents/skills/external-fixture").exists())

    def test_unknown_name_and_dry_run_do_not_mutate(self):
        self.run_installer("-Only", "typo", expected=1)
        self.assertTrue(all(not (self.profile / p).exists() for p in (".codex", ".agents", "tools")))
        self.run_installer("-Only", "example", "-Target", "codex", "-DryRun")
        self.assertTrue(all(not (self.profile / p).exists() for p in (".codex", ".agents", "tools")))

    def test_real_directory_backup_and_uninstall_preserve_contents(self):
        target = self.profile / ".codex/skills/example"
        target.mkdir(parents=True)
        (target / "user.txt").write_text("user content")
        self.run_installer("-Only", "example", "-Target", "codex")
        backups = list((self.profile / ".codex").glob("skills.backup-*"))
        self.assertEqual(len(backups), 1)
        self.assertEqual((backups[0] / "example/user.txt").read_text(), "user content")
        self.run_installer("-Only", "example", "-Target", "codex", "-Uninstall")
        self.assertFalse(target.exists())
        self.assertTrue((self.repo / "skills/example/SKILL.md").exists())
        self.assertTrue((backups[0] / "example/user.txt").exists())

    def test_only_office_skill_links_shared(self):
        self.run_installer("-Only", "xlsx", "-Target", "codex")
        target = self.profile / ".codex/skills/xlsx"
        self.assertEqual(target.resolve(), (self.repo / "skills/xlsx").resolve())
        shared = self.profile / "tools/shared"
        self.assertTrue(shared.exists())
        self.assertEqual(shared.resolve(), (self.repo / "shared").resolve())
        self.assertFalse((self.profile / ".codex/skills/example").exists())

    def test_shared_foreign_junction_replaced_without_deleting_source(self):
        shared = self.profile / "tools/shared"
        shared.parent.mkdir()
        command = f"New-Item -ItemType Junction -Path '{shared}' -Target '{self.external}' | Out-Null"
        subprocess.run([SHELL, "-NoProfile", "-Command", command], check=True, env=self.environment, capture_output=True)
        self.run_installer("-Only", "token-efficient-workflow", "-Target", "codex")
        self.assertEqual(shared.resolve(), (self.repo / "shared").resolve())
        self.assertTrue((self.external / "SKILL.md").exists())

    def test_preset_installs_members_only(self):
        self.run_installer("-Preset", "core", "-Target", "codex")
        target = self.profile / ".codex/skills/example"
        self.assertEqual(target.resolve(), (self.repo / "skills/example").resolve())
        self.assertFalse((self.profile / ".codex/skills/xlsx").exists())

    def test_no_arguments_install_core_preset_only(self):
        self.run_installer("-Target", "codex")
        self.assertEqual((self.profile / ".codex/skills/example").resolve(), (self.repo / "skills/example").resolve())
        self.assertFalse((self.profile / ".codex/skills/xlsx").exists())
        self.assertFalse((self.profile / "tools/shared").exists())

    def test_preset_all_installs_everything_and_bare_uninstall_removes_it(self):
        self.run_installer("-Preset", "all", "-Target", "codex")
        for name in ("example", "token-efficient-workflow", "xlsx", "external-fixture"):
            self.assertTrue((self.profile / ".codex/skills" / name).exists(), name)
        self.assertEqual((self.profile / "tools/shared").resolve(), (self.repo / "shared").resolve())
        self.run_installer("-Uninstall")
        self.assertEqual(list((self.profile / ".codex/skills").iterdir()), [])
        self.assertFalse((self.profile / "tools/shared").exists())
        self.assertTrue((self.repo / "skills/xlsx/SKILL.md").exists())
        self.assertTrue((self.external / "SKILL.md").exists())

    def test_preset_rejects_unknown_and_only(self):
        self.run_installer("-Preset", "typo", expected=1)
        self.run_installer("-Preset", "core", "-Only", "example", expected=1)
        self.assertTrue(all(not (self.profile / p).exists() for p in (".codex", ".agents", "tools")))

    def make_junction(self, path, target):
        path.parent.mkdir(parents=True, exist_ok=True)
        command = f"New-Item -ItemType Junction -Path '{path}' -Target '{target}' | Out-Null"
        subprocess.run([SHELL, "-NoProfile", "-Command", command], check=True, env=self.environment, capture_output=True)

    def test_dependency_is_never_linked_and_old_junctions_are_removed(self):
        old = self.profile / ".claude/skills/dep-fixture"
        self.make_junction(old, self.dependency)
        real = self.profile / ".cursor/skills/dep-fixture"
        real.mkdir(parents=True)
        out = self.run_installer("-Target", "claude")
        self.assertFalse(old.exists() or old.is_junction())
        self.assertIn("源已就位", out)
        self.run_installer()
        self.assertTrue(real.is_dir() and not real.is_junction())
        self.assertFalse((self.profile / ".agents/skills/dep-fixture").exists())
        self.assertTrue(self.dependency.is_dir())

    def test_missing_dependency_prints_clone_hint(self):
        self.dependency.rmdir()
        out = self.run_installer("-Target", "codex")
        self.assertIn("git clone https://example.invalid/dep.git", out)
        self.assertNotIn("dep-fixture", self.run_installer("-Only", "xlsx", "-Target", "codex"))

    def test_uninstall_removes_old_dependency_junctions(self):
        old = self.profile / ".agents/skills/dep-fixture"
        self.make_junction(old, self.dependency)
        self.run_installer("-Uninstall")
        self.assertFalse(old.exists() or old.is_junction())
        self.assertTrue(self.dependency.is_dir())

    def test_external_source_equal_destination_is_preserved(self):
        target = self.profile / ".codex/skills/external-fixture"
        target.mkdir(parents=True)
        (target / "SKILL.md").write_text("original")
        self.environment["INSTALL_TEST_EXTERNAL"] = str(target)
        self.run_installer("-Only", "external-fixture", "-Target", "codex")
        self.assertFalse(target.is_junction())
        self.assertEqual((target / "SKILL.md").read_text(), "original")

    def test_external_local_json_overrides_source_path(self):
        override = self.base / "external-override"
        override.mkdir()
        (override / "SKILL.md").write_text("override fixture")
        (self.repo / "external.local.json").write_text(json.dumps([
            {"name": "external-fixture", "path": str(override), "targets": ["codex"]}]))
        self.run_installer("-Only", "external-fixture", "-Target", "codex")
        target = self.profile / ".codex/skills/external-fixture"
        self.assertEqual(target.resolve(), override.resolve())

    def test_target_dir_install_idempotent_uninstall_and_conflict(self):
        custom = self.base / "custom-host-skills"
        self.run_installer("-Only", "example", "-TargetDir", str(custom), "-Target", "codex", expected=1)
        self.run_installer("-Only", "example", "-TargetDir", str(custom))
        link = custom / "example"
        self.assertEqual(link.resolve(), (self.repo / "skills/example").resolve())
        self.assertFalse((self.profile / ".codex").exists())
        self.assertFalse((self.profile / ".agents").exists())
        self.run_installer("-Only", "example", "-TargetDir", str(custom))
        self.assertEqual(list(self.base.glob("custom-host-skills.backup-*")), [])
        self.run_installer("-Only", "example", "-TargetDir", str(custom), "-Uninstall")
        self.assertFalse(link.exists() or link.is_junction())
        self.assertTrue((self.repo / "skills/example/SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
