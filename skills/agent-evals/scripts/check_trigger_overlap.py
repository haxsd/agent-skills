#!/usr/bin/env python3
"""Offline description-overlap analyzer for skills/*/SKILL.md (stdlib only)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys


STOP_EN = {
    "use", "used", "using", "when", "for", "the", "and", "with", "from", "that",
    "this", "not", "are", "into", "only", "your", "you", "can", "will", "should",
    "may", "also", "have", "has", "had", "but", "without", "before", "after",
    "need", "needs", "want", "make", "get", "set", "new", "one", "two", "all",
    "any", "out", "off", "per", "via", "etc", "skill", "skills", "command",
    "file", "files", "code", "codebase", "user", "users", "existing", "instead",
    "avoid", "does", "did", "how", "what", "which", "where", "why", "who",
    "there", "their", "then", "than", "them", "they", "been", "being", "were",
    "was", "is", "am", "an", "as", "at", "by", "in", "of", "on", "or", "to",
    "if", "it", "be", "no", "so", "up", "we", "us", "my", "me", "our", "he",
    "she", "its", "more", "most", "other", "such", "each", "both", "over",
    "under", "about", "against", "between", "through", "during", "within", "same",
    "different", "first", "last", "also", "always", "never", "must", "cannot",
    "don", "should", "would", "could", "might", "must", "shall", "task", "tasks",
}

STOP_ZH = {
    "使用", "用于", "需要", "支持", "提供", "处理", "进行", "可以", "不要", "避免",
    "任务", "问题", "文件", "代码", "项目", "技能", "工具", "配置", "检查", "生成",
    "修改", "修复", "分析", "设计", "测试", "验证", "审查", "定位", "实现", "开发",
    "日常", "通用", "常见", "用户", "要求", "场景", "时候", "相关", "以及", "或者",
    "如果", "不是", "没有", "通过", "直接", "自动", "手动", "完整", "简单", "复杂",
    "独立", "当前", "已有", "现有", "新增", "变更", "操作", "流程", "规则", "说明",
    "信息", "系统", "应用", "服务", "结果", "输出", "输入", "运行", "执行", "排查",
    "优先", "默认", "明确", "边界", "指南", "编写", "创建", "整理", "处理", "排查",
    "修复", "排查", "规范", "约定", "方法", "方式", "步骤", "清单", "示例", "情况",
    "内容", "结合", "根据", "按照", "按照", "之前", "之后", "同时", "保持", "确保",
    "防止", "防止", "禁止", "只能", "必须", "应该", "已经", "正在", "所有", "部分",
}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        field = re.match(r"^([a-zA-Z][\w-]*):\s*(.*)$", line)
        if not field:
            continue
        key, value = field.groups()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key] = value
    return fields


def extract_tokens(text: str) -> set[str]:
    lowered = text.lower()
    tokens: set[str] = set()
    for word in re.findall(r"[a-z][a-z0-9_-]{2,}", lowered):
        if word not in STOP_EN:
            tokens.add(word)
        for part in re.split(r"[-_]", word):
            if len(part) >= 3 and part not in STOP_EN:
                tokens.add(part)
    for run in re.findall(r"[\u4e00-\u9fff]{2,}", text):
        if len(run) >= 2 and run not in STOP_ZH:
            tokens.add(run)
        # Bigrams and trigrams give useful signal without splitting on stop punctuation.
        for n in (2, 3):
            if len(run) < n:
                continue
            for i in range(len(run) - n + 1):
                gram = run[i : i + n]
                if gram not in STOP_ZH:
                    tokens.add(gram)
    return tokens


def load_skill_descriptions(skills_dir: Path) -> list[dict]:
    entries: list[dict] = []
    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        try:
            text = skill_md.read_text(encoding="utf-8-sig")
        except OSError:
            continue
        fields = parse_frontmatter(text)
        name = fields.get("name") or skill_md.parent.name
        desc = fields.get("description", "")
        entries.append({"name": name, "description": desc, "path": str(skill_md)})
    return entries


def analyze_overlaps(skills_dir: Path, *, threshold: float = 0.18, top: int = 15) -> dict:
    entries = load_skill_descriptions(skills_dir)
    token_sets = [(e["name"], extract_tokens(e["description"])) for e in entries]
    pairs: list[dict] = []
    max_jaccard = 0.0
    for i in range(len(token_sets)):
        name_a, set_a = token_sets[i]
        if not set_a:
            continue
        for j in range(i + 1, len(token_sets)):
            name_b, set_b = token_sets[j]
            if not set_b:
                continue
            shared = set_a & set_b
            if not shared:
                continue
            union = set_a | set_b
            jac = len(shared) / len(union)
            if jac > max_jaccard:
                max_jaccard = jac
            if jac >= threshold:
                pairs.append(
                    {
                        "a": name_a,
                        "b": name_b,
                        "jaccard": round(jac, 4),
                        "shared": sorted(shared)[:20],
                    }
                )
    pairs.sort(key=lambda item: (-item["jaccard"], item["a"], item["b"]))
    return {
        "skillsDir": str(skills_dir.resolve()),
        "count": len(entries),
        "threshold": threshold,
        "maxJaccard": round(max_jaccard, 4),
        "pairs": pairs[: max(0, top)],
    }


def default_skills_dir() -> Path:
    return Path(__file__).resolve().parents[2]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Detect high keyword overlap between skill frontmatter descriptions."
    )
    parser.add_argument("--skills-dir", type=Path, default=None, help="directory containing <skill>/SKILL.md")
    parser.add_argument("--threshold", type=float, default=0.18, help="minimum Jaccard similarity (default 0.18)")
    parser.add_argument("--top", type=int, default=15, help="max pairs to return (default 15)")
    parser.add_argument("--fail-above", type=float, default=None, help="exit 1 if max Jaccard exceeds this value")
    parser.add_argument("--json", action="store_true", help="emit JSON output")
    args = parser.parse_args(argv)

    skills_dir = args.skills_dir or default_skills_dir()
    if not skills_dir.is_dir():
        print(f"ERROR: skills dir not found: {skills_dir}", file=sys.stderr)
        return 2
    report = analyze_overlaps(skills_dir, threshold=args.threshold, top=args.top)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"Scanned {report['count']} skills; max Jaccard={report['maxJaccard']}; "
            f"pairs >= {report['threshold']}: {len(report['pairs'])}"
        )
        for item in report["pairs"]:
            print(
                f"  {item['jaccard']:.3f}  {item['a']} <-> {item['b']}  "
                f"shared={','.join(item['shared'][:8])}"
            )
    if args.fail_above is not None and report["maxJaccard"] > args.fail_above:
        print(
            f"ERROR: max Jaccard {report['maxJaccard']} exceeds --fail-above {args.fail_above}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
