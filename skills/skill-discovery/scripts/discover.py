#!/usr/bin/env python3
"""Zero-dependency catalog search for agent-skills (stdlib only)."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys


SYNONYMS: dict[str, tuple[str, ...]] = {
    "ppt": ("pptx", "powerpoint", "幻灯片", "演示文稿"),
    "幻灯片": ("pptx", "powerpoint", "slide", "slides"),
    "word": ("docx", "文档"),
    "excel": ("xlsx", "表格", "spreadsheet"),
    "表格": ("xlsx", "excel", "csv"),
    "逆向": ("reverse", "reverse-skill", "apk", "binary", "deobfuscat"),
    "apk": ("reverse-skill", "android", "逆向"),
    "审美": ("frontend-taste", "ui-ux", "design", "视觉"),
    "前端": ("frontend", "ui-styling", "ui-ux", "web-design", "tailwind", "react"),
    "安全": ("security", "threat-model", "variant-analysis", "audit"),
    "漏洞": ("security-audit", "variant-analysis", "threat-model"),
    "扫描": ("skill-scanner", "scan"),
    "提示词": ("prompt", "prompt-optimizer"),
    "prompt": ("prompt-optimizer", "提示词"),
    "去ai味": ("work-humanizer", "humanizer", "说人话"),
    "去ai腔": ("work-humanizer", "humanizer", "说人话"),
    "说人话": ("work-humanizer", "humanizer"),
    "画图": ("excalidraw", "diagram", "canvas-design", "架构图"),
    "架构图": ("excalidraw-diagrams", "diagram"),
    "论文": ("source-research", "research", "paper"),
    "性能": ("performance", "performance-optimization"),
    "java": ("java-spring-boot", "spring"),
    "spring": ("java-spring-boot", "springboot"),
    "eval": ("agent-evals", "评估", "评测"),
    "评估": ("agent-evals", "eval"),
    "评测": ("agent-evals", "eval"),
    "docker": ("docker-and-compose", "dockerfile", "compose", "容器"),
    "容器": ("docker-and-compose", "dockerfile", "docker", "compose"),
    "迁移": ("database-migrations", "migration", "schema", "零停机"),
    "migration": ("database-migrations", "迁移", "schema"),
    "日志": ("observability-and-logging", "可观测", "logging", "tracing"),
    "可观测": ("observability-and-logging", "日志", "otel", "metrics"),
    "otel": ("observability-and-logging", "可观测", "tracing"),
    "发版": ("release-engineering", "release", "changelog", "版本"),
    "release": ("release-engineering", "发版", "changelog"),
    "changelog": ("release-engineering", "发版", "release"),
    "cli": ("agent-cli-design", "命令行", "json"),
}

PRIORITY_RANK = {"P0": 0, "P1": 1, "P2": 2}
VALUE_RANK = {"high": 0, "medium": 1, "low": 2}


def resolve_root(explicit: str | None = None) -> Path:
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit))
    else:
        script_root = Path(__file__).resolve().parents[3]
        candidates.append(script_root)
        env_root = os.environ.get("AGENTSKILLS_ROOT", "").strip()
        if env_root:
            candidates.append(Path(env_root))
        home = Path.home()
        for base in (home / "Desktop", home / "Projects", home):
            for name in ("agentskills", "agent-skills"):
                candidates.append(base / name)
    for cand in candidates:
        try:
            resolved = cand.expanduser().resolve()
        except OSError:
            continue
        if (resolved / "catalog.json").is_file():
            return resolved
    raise FileNotFoundError(
        "Cannot locate agent-skills repository (catalog.json not found). "
        "Pass --root or set AGENTSKILLS_ROOT."
    )


def expand_terms(query: str) -> list[str]:
    raw_tokens = [t.strip().lower() for t in re.split(r"[\s,|/]+", query) if t.strip()]
    terms: list[str] = []
    seen: set[str] = set()
    for token in raw_tokens:
        if token not in seen:
            seen.add(token)
            terms.append(token)
        for key, extras in SYNONYMS.items():
            if token == key or (len(token) >= 2 and token in key):
                for ex in extras:
                    ex_l = ex.lower()
                    if ex_l not in seen:
                        seen.add(ex_l)
                        terms.append(ex_l)
    return terms


def score_entry(entry: dict, raw_query: str, terms: list[str]) -> int:
    if not terms:
        return 1
    name = (entry.get("name") or "").lower()
    category = (entry.get("category") or "").lower()
    summary = (entry.get("summary") or "").lower()
    unique = (entry.get("uniqueValue") or "").lower()
    scenarios = " ".join(entry.get("scenarios") or []).lower()
    q_l = raw_query.strip().lower()
    score = 0
    if q_l and q_l == name:
        score += 100
    elif q_l and q_l in name:
        score += 40
    primary_tokens = {t.strip().lower() for t in re.split(r"[\s,|/]+", raw_query) if t.strip()}
    for term in terms:
        weight = 2 if term in primary_tokens else 1
        if term in name:
            score += 12 * weight
        if term in category:
            score += 4 * weight
        if term in summary:
            score += 6 * weight
        if term in unique:
            score += 4 * weight
        if term in scenarios:
            score += 3 * weight
    return score


def load_external_meta(root: Path) -> dict[str, dict]:
    path = root / "external.json"
    if not path.is_file():
        return {}
    try:
        items = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    return {item["name"]: item for item in items if isinstance(item, dict) and item.get("name")}


def search_catalog(
    root: Path,
    query: str = "",
    *,
    category: str | None = None,
    include_external: bool = False,
    limit: int = 5,
) -> dict:
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8-sig"))
    allowed_states = {"active", "external"} if include_external else {"active"}
    ext_meta = load_external_meta(root) if include_external else {}
    terms = expand_terms(query) if query.strip() else []
    ranked: list[tuple[tuple, dict]] = []

    for entry in catalog.get("skills") or []:
        state = entry.get("state")
        name = entry.get("name") or ""
        if state not in allowed_states:
            continue
        if name == "skill-discovery":
            continue
        if category and entry.get("category") != category:
            continue
        sc = score_entry(entry, query, terms)
        if query.strip() and sc <= 0:
            continue
        sort_key = (
            -sc,
            PRIORITY_RANK.get(entry.get("priority", "P9"), 9),
            VALUE_RANK.get(entry.get("value", "low"), 9),
            name,
        )
        item = {
            "name": name,
            "state": state,
            "category": entry.get("category"),
            "value": entry.get("value"),
            "priority": entry.get("priority"),
            "readiness": entry.get("readiness"),
            "summary": entry.get("summary"),
            "score": sc,
        }
        if state == "active":
            item["skillMdPath"] = str((root / "skills" / name / "SKILL.md").resolve())
        elif state == "external" and name in ext_meta:
            meta = ext_meta[name]
            item["external"] = {
                "link": meta.get("link", True),
                "usedBy": meta.get("usedBy", []),
                "repository": meta.get("repository", ""),
                "path": meta.get("path", ""),
            }
        ranked.append((sort_key, item))

    ranked.sort(key=lambda pair: pair[0])
    total = len(ranked)
    results = [pair[1] for pair in ranked[: max(0, limit)]]
    return {
        "root": str(root),
        "query": query,
        "category": category,
        "expandedTerms": terms,
        "totalMatches": total,
        "results": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Search agent-skills catalog.json without modifying the repository."
    )
    parser.add_argument("query", nargs="?", default="", help="search keywords")
    parser.add_argument("--query", dest="query_flag", help="search keywords (alternative to positional)")
    parser.add_argument("--root", help="explicit agent-skills repository root")
    parser.add_argument("--category", help="filter by category id")
    parser.add_argument("--list-categories", action="store_true", help="list available categories and exit")
    parser.add_argument("--include-external", action="store_true", help="include external entries")
    parser.add_argument("--limit", type=int, default=5, help="maximum results to return (default: 5)")
    parser.add_argument("--json", action="store_true", help="emit JSON output")
    args = parser.parse_args(argv)

    try:
        root = resolve_root(args.root)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.list_categories:
        catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8-sig"))
        cats = catalog.get("categories") or []
        if args.json:
            print(json.dumps({"root": str(root), "categories": cats}, ensure_ascii=False, indent=2))
        else:
            for c in cats:
                print(f"{c['id']}\t{c['title']}")
        return 0

    query = args.query_flag if args.query_flag is not None else args.query
    payload = search_catalog(
        root,
        query,
        category=args.category,
        include_external=args.include_external,
        limit=args.limit,
    )
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        if not payload["results"]:
            print("No matching active skills found.")
            return 0
        for item in payload["results"]:
            print(
                f"- {item['name']} [{item['category']} | {item['value']}/{item['priority']}]"
                f"\n  {item['summary']}"
            )
            if "skillMdPath" in item:
                print(f"  SKILL.md: {item['skillMdPath']}")
            elif "external" in item:
                ext = item["external"]
                if ext.get("link") is False:
                    print(f"  external (link=false, usedBy={','.join(ext.get('usedBy') or [])}): {ext.get('repository')}")
                else:
                    print(f"  external path: {ext.get('path')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
