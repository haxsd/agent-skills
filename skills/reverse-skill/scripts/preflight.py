#!/usr/bin/env python3
"""Read-only preflight for an external reverse-skill package."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys


RULE_FILES = ("RULES_zh.md", "RULES.md")
REQUIRED_FILES = (
    "skills/MASTER-ROUTING.md",
    "skills/registry.json",
    "skills/scripts/route-rules.tsv",
    "skills/scripts/check_tools.py",
    "skills/case-review/scripts/review_case.py",
)
SCRIPT_PAIRS = {
    "pwsh": ("skills/scripts/master-route.ps1", "skills/scripts/case-init.ps1"),
    "bash": ("skills/scripts/master-route.sh", "skills/scripts/case-init.sh"),
}
OPTIONAL_FILES = (
    "VERSION",
    "skills/core/scope-contract.md",
    "skills/core/evidence-labels.md",
    "skills/core/phase-contracts.json",
    "skills/scripts/preflight.py",
    "skills/scripts/check-tools.ps1",
    "skills/scripts/check-tools.sh",
    "skills/scripts/master-route.ps1",
    "skills/scripts/case-init.ps1",
    "skills/scripts/master-route.sh",
    "skills/scripts/case-init.sh",
)


def readable_file(root, relative):
    path = root / relative
    return path.is_file() and os.access(path, os.R_OK)


def inspect_root(raw_root):
    root = Path(raw_root).expanduser().resolve()
    report = {
        "ok": False,
        "root": str(root),
        "ruleFiles": [],
        "scriptPairs": {},
        "missingRequired": [],
        "optional": {},
    }
    if not root.is_dir():
        report["error"] = "root directory does not exist"
        return report
    rules = [name for name in RULE_FILES if readable_file(root, name)]
    report["ruleFiles"] = rules
    if not rules:
        report["missingRequired"].append("RULES_zh.md or RULES.md")
    for relative in REQUIRED_FILES:
        if not readable_file(root, relative):
            report["missingRequired"].append(relative)
    for label, pair in SCRIPT_PAIRS.items():
        report["scriptPairs"][label] = all(readable_file(root, rel) for rel in pair)
    if not any(report["scriptPairs"].values()):
        report["missingRequired"].append(
            "skills/scripts/master-route.{ps1,sh} + case-init.{ps1,sh} (at least one complete pair)"
        )
    for relative in OPTIONAL_FILES:
        report["optional"][relative] = readable_file(root, relative)
    report["ok"] = not report["missingRequired"]
    return report


def candidate_roots(explicit=None):
    candidates = []
    sources = []
    if explicit:
        candidates.append(Path(explicit))
        sources.append("explicit")
    elif os.environ.get("REVERSE_SKILL_ROOT"):
        candidates.append(Path(os.environ["REVERSE_SKILL_ROOT"]))
        sources.append("REVERSE_SKILL_ROOT")
    home = Path.home()
    # Prefer haxsd/reverse-skills install path; keep singular as compat.
    for label, path in (
        ("default-reverse-skills", home / "tools" / "reverse-skills"),
        ("compat-reverse-skill", home / "tools" / "reverse-skill"),
    ):
        candidates.append(path)
        sources.append(label)
    unique = []
    seen = set()
    for source, candidate in zip(sources, candidates):
        resolved = candidate.expanduser().resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append((source, resolved))
    return unique


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check an external reverse-skill package without modifying it."
    )
    parser.add_argument("--root", help="explicit external skill-pack root")
    args = parser.parse_args(argv)
    if args.root:
        report = inspect_root(args.root)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["ok"] else 2
    tested = []
    for source, root in candidate_roots():
        report = inspect_root(root)
        report["source"] = source
        tested.append(report)
        if report["ok"]:
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0
    print(
        json.dumps(
            {
                "ok": False,
                "error": "external reverse-skills package was not found or is incomplete",
                "tested": tested,
                "next": (
                    "git clone https://github.com/haxsd/reverse-skills.git "
                    "into ~/tools/reverse-skills (or %USERPROFILE%\\tools\\reverse-skills), "
                    "or set REVERSE_SKILL_ROOT / pass --root."
                ),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
