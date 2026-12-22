#!/usr/bin/env bash
# agent-skills 安装器（Linux / macOS）：把本仓库的 skill 以符号链接挂进各 agent 的技能目录。
# 与 install.ps1 同一套目标布局、同一份 manifest.json / external.json，行为一致：
#   - 幂等；仓库是唯一事实来源，技能目录里只放链接。
#   - 覆盖真实目录前先备份到 <目标目录>.backup-<时间戳>/，绝不静默删除。
#   - 默认只装 presets.core；全量用 --preset all；卸载只删本仓库建立的链接。
# 依赖：bash 3.2+（macOS 自带即可）、python3（只用来读 JSON）。
#
# 用法：
#   ./install.sh [--dry-run]                     安装核心集
#   ./install.sh --preset all                    安装全部启用技能与外部技能
#   ./install.sh --only pdf-toolkit,xlsx         只装指定技能（与 --preset 互斥）
#   ./install.sh --target claude                 只处理一个平台目录
#   ./install.sh --target-dir /path/to/skills    挂载或卸载到自定义目录（与显式 --target 互斥）
#   ./install.sh --uninstall [--only ...]        删除本仓库建立的链接（不带 --only/--preset 时删全部）
#   ./install.sh --list                          列出 presets 与启用技能
set -euo pipefail

usage() { sed -n '2,17p' "$0" | sed 's/^# \{0,1\}//'; }

TARGET=all; TARGET_DIR=""; ONLY=""; PRESET=""; DRY=0; UNINSTALL=0; LIST=0
while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGET="${2:?--target 需要参数}"; shift 2 ;;
    --target=*) TARGET="${1#*=}"; shift ;;
    --target-dir) TARGET_DIR="${2:?--target-dir 需要参数}"; shift 2 ;;
    --target-dir=*) TARGET_DIR="${1#*=}"; shift ;;
    --only) ONLY="${2:?--only 需要参数}"; shift 2 ;;
    --only=*) ONLY="${1#*=}"; shift ;;
    --preset) PRESET="${2:?--preset 需要参数}"; shift 2 ;;
    --preset=*) PRESET="${1#*=}"; shift ;;
    --dry-run) DRY=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    --list) LIST=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "未知参数：$1" >&2; usage >&2; exit 2 ;;
  esac
done

case "$TARGET" in agents|cursor|devin|claude|codex|all) ;; *) echo "未知 --target：$TARGET" >&2; exit 2 ;; esac
if [ -n "$TARGET_DIR" ] && [ "$TARGET" != all ]; then echo "--target-dir 与显式 --target 不能同时使用" >&2; exit 2; fi
command -v python3 >/dev/null 2>&1 || { echo "需要 python3 读取 manifest.json" >&2; exit 2; }

REPO="$(cd "$(dirname "$0")" && pwd -P)"
SKILLS_ROOT="$REPO/skills"
[ -d "$SKILLS_ROOT" ] || { echo "找不到 skills 目录：$SKILLS_ROOT" >&2; exit 1; }
[ -f "$REPO/manifest.json" ] || { echo "找不到 manifest.json" >&2; exit 1; }

target_dir() {
  case "$1" in
    custom) echo "$TARGET_DIR" ;;
    agents) echo "$HOME/.agents/skills" ;; cursor) echo "$HOME/.cursor/skills" ;;
    devin) echo "$HOME/.devin/skills" ;; claude) echo "$HOME/.claude/skills" ;;
    codex) echo "$HOME/.codex/skills" ;;
  esac
}
ALL_TARGETS="agents cursor devin claude codex"
if [ -n "$TARGET_DIR" ]; then
  ALL_TARGETS="custom"
  TARGET="custom"
fi

# 读 JSON：输出「库内技能<TAB>目标列表」「ext<TAB>名字<TAB>源路径<TAB>目标列表」。
# external.json 的 path 按 Windows 写法登记：%USERPROFILE% 映射到 ${HOME}，其余 %VAR% 取环境变量，反斜杠转成 /。
PLAN="$(python3 - "$REPO" "$ONLY" "$PRESET" "$UNINSTALL" "$LIST" <<'PY'
import json, os, re, sys
repo, only, preset, uninstall, list_mode = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] == "1", sys.argv[5] == "1"
def load(name, default):
    path = os.path.join(repo, name)
    if not os.path.exists(path): return default
    with open(path, encoding="utf-8") as f: return json.load(f)
manifest = load("manifest.json", {})
presets = manifest.get("presets", {})
entries = {e["name"]: e for e in manifest.get("skills", [])}
names = sorted(d for d in os.listdir(os.path.join(repo, "skills")) if os.path.isdir(os.path.join(repo, "skills", d)))
ext_map = {}
for fname in ("external.json", "external.local.json"):
    for e in load(fname, []):
        if e.get("name") and e.get("path"):
            ext_map[e["name"]] = e
externals = list(ext_map.values())
# link=false：只读依赖，由 usedBy 里的入口技能按固定路径读取，不挂进技能目录。
deps = [e for e in externals if e.get("link") is False]
externals = [e for e in externals if e.get("link") is not False]
if list_mode:
    for key, members in presets.items(): print(f"LIST\tpreset {key}（{len(members)}）：{', '.join(members)}")
    print(f"LIST\t全部启用技能（{len(names)}）：{', '.join(names)}")
    print(f"LIST\t外部技能：{', '.join(e['name'] for e in externals) or '无'}")
    for e in deps: print(f"LIST\t只读依赖：{e['name']}（供 {', '.join(e.get('usedBy', []))} 读取，不挂进技能目录）")
    sys.exit(0)
wanted = [x for x in re.split(r"[,\s]+", only) if x]
if preset and wanted: sys.exit("--preset 与 --only 不能同时使用")
if not preset and not wanted: preset = "all" if uninstall else "core"
if preset and preset != "all":
    if preset not in presets: sys.exit(f"未知 preset：{preset}")
    wanted = list(presets[preset])
if wanted:
    known = set(names) | {e["name"] for e in externals} | {e["name"] for e in deps}
    unknown = [x for x in wanted if x not in known]
    if unknown: sys.exit("未知 skill：" + ", ".join(unknown))
    names = [n for n in names if n in wanted]
    externals = [e for e in externals if e["name"] in wanted]
consumers = {"token-efficient-workflow", "xlsx", "docx", "pptx"}
print("SCOPE\t" + (f"--only {','.join(wanted)}" if not preset else f"preset {preset}"))
print("SHARED\t" + ("1" if preset == "all" or consumers & set(names) else "0"))
universal = ["agents", "cursor", "devin", "claude"]
for n in names:
    targets = []
    for t in entries.get(n, {}).get("defaultTargets", ["agents"]):
        targets += universal if t == "agents" else [t]
    print(f"SKILL\t{n}\t{' '.join(targets)}")
def expand(p):
    p = re.sub(r"%USERPROFILE%", lambda m: os.environ.get("HOME", ""), p, flags=re.I)
    p = re.sub(r"%([^%]+)%", lambda m: os.environ.get(m.group(1), m.group(0)), p)
    p = p.replace("\\", "/")
    if not os.path.isabs(p): p = os.path.join(repo, p)
    return os.path.abspath(p)
for e in deps:
    want = e["name"] in wanted or bool(set(e.get("usedBy", [])) & set(names))
    print(f"DEP\t{e['name']}\t{expand(e['path'])}\t{int(want)}\t{e.get('repository', '')}\t{','.join(e.get('usedBy', []))}")
for e in externals:
    print(f"EXT\t{e['name']}\t{expand(e['path'])}\t{' '.join(e.get('targets') or universal)}")
PY
)" || exit 1

if [ "$LIST" = 1 ]; then printf '%s\n' "$PLAN" | cut -f2-; exit 0; fi

STAMP="$(date +%Y%m%d-%H%M%S)"
LINKED=0; SKIPPED=0; BACKED=0; MISSING=0

run() { if [ "$DRY" = 1 ]; then echo "  [dry-run] $*"; else "$@"; fi; }
is_ours() { [ -L "$1" ] && [ "$(readlink "$1")" = "$2" ]; }

# 把 $1（目标）指向 $2（源）；$3 是备份根目录，$4 是显示名。
link_one() {
  local dst="$1" src="$2" bkroot="$3" label="$4"
  if [ "$UNINSTALL" = 1 ]; then
    if is_ours "$dst" "$src"; then run rm "$dst"; [ "$DRY" = 1 ] || echo "  已删除链接 $label"; LINKED=$((LINKED+1)); fi
    return
  fi
  if is_ours "$dst" "$src"; then echo "  = ${label}（已就位）"; SKIPPED=$((SKIPPED+1)); return; fi
  if [ -L "$dst" ]; then
    run rm "$dst"
  elif [ -e "$dst" ]; then
    [ "$DRY" = 1 ] || mkdir -p "$bkroot"
    run mv "$dst" "$bkroot/"
    [ "$DRY" = 1 ] || echo "  ~ $label 已备份到 $bkroot/"
    BACKED=$((BACKED+1))
  fi
  [ "$DRY" = 1 ] || mkdir -p "$(dirname "$dst")"
  run ln -s "$src" "$dst"
  [ "$DRY" = 1 ] || echo "  + $label"
  LINKED=$((LINKED+1))
}

echo ""
echo "仓库:   $REPO"
if [ "$UNINSTALL" = 1 ]; then echo "模式:   卸载"; elif [ "$DRY" = 1 ]; then echo "模式:   演练"; else echo "模式:   安装"; fi
echo "范围:   $(printf '%s\n' "$PLAN" | awk -F'\t' '$1=="SCOPE"{print $2}')"
echo ""

# ---------- 1. shared/ → ~/tools/shared ----------
if [ -d "$REPO/shared" ] && printf '%s\n' "$PLAN" | grep -q "^SHARED	1"; then
  echo "[shared]"
  SHARED_DST="$HOME/tools/shared"
  if [ "$UNINSTALL" = 1 ] && ! is_ours "$SHARED_DST" "$REPO/shared"; then
    echo "  跳过（不是本仓库建的链接）：$SHARED_DST"
  else
    link_one "$SHARED_DST" "$REPO/shared" "$SHARED_DST.backup-$STAMP" "$SHARED_DST"
  fi
  echo ""
fi

# ---------- 2. 清理孤儿链接（指向本仓库 skills/ 下已不存在的目录） ----------
echo "[orphans]"
ORPHANS=0
for t in $ALL_TARGETS; do
  [ "$TARGET" = all ] || [ "$TARGET" = "$t" ] || continue
  root="$(target_dir "$t")"
  [ -d "$root" ] || continue
  for item in "$root"/* "$root"/.[!.]*; do
    [ -L "$item" ] || continue
    dest="$(readlink "$item")"
    case "$dest" in "$SKILLS_ROOT"/*) ;; *) continue ;; esac
    [ -e "$dest" ] && continue
    run rm "$item"
    echo "  - $(basename "$item")（旧链接，源已归档/移走）"
    ORPHANS=$((ORPHANS+1))
  done
done
[ "$ORPHANS" = 0 ] && echo "  无孤儿链接"
echo ""

# ---------- 3. 库内技能 ----------
for t in $ALL_TARGETS; do
  [ "$TARGET" = all ] || [ "$TARGET" = "$t" ] || continue
  root="$(target_dir "$t")"
  echo "[$t]  $root"
  while IFS="$(printf '\t')" read -r kind name targets; do
    [ "$kind" = SKILL ] || continue
    # 卸载时每个平台目录都查一遍：只删指向本仓库的链接，不受 manifest 默认目标限制。
    if [ "$TARGET" = all ] && [ "$UNINSTALL" = 0 ]; then case " $targets " in *" $t "*) ;; *) continue ;; esac; fi
    link_one "$root/$name" "$SKILLS_ROOT/$name" "$root.backup-$STAMP" "$name"
  done <<PLAN_EOF
$PLAN
PLAN_EOF
  echo ""
done

# ---------- 4. 外部技能（external.json） ----------
if printf '%s\n' "$PLAN" | grep -q "^EXT	"; then
  echo "[external]"
  while IFS="$(printf '\t')" read -r kind name src targets; do
    [ "$kind" = EXT ] || continue
    if [ ! -e "$src" ]; then echo "  ! ${name}：源不存在 $src"; MISSING=$((MISSING+1)); continue; fi
    if [ "$TARGET" != all ]; then targets="$TARGET"; elif [ "$UNINSTALL" = 1 ]; then targets="$ALL_TARGETS"; fi
    for t in $targets; do
      root="$(target_dir "$t")"; [ -n "$root" ] || continue
      dst="$root/$name"
      if [ "$(cd "$src" 2>/dev/null && pwd -P)" = "$(cd "$dst" 2>/dev/null && pwd -P)" ] && [ ! -L "$dst" ]; then
        echo "  = ${name}（源已在目标目录，保留真实目录）"; SKIPPED=$((SKIPPED+1)); continue
      fi
      link_one "$dst" "$src" "$root.backup-$STAMP" "${name}（${t}）"
    done
  done <<PLAN_EOF
$PLAN
PLAN_EOF
  echo ""
fi

# ---------- 5. 只读依赖（link=false） ----------
# 不挂链接；清理旧版本安装器留下的同名链接（只删链接，不碰真实目录和源）。
# 入口技能在本次范围内而依赖缺失时，提示 clone 命令，不自动下载。
if printf '%s\n' "$PLAN" | grep -q "^DEP	"; then
  echo "[dependencies]"
  while IFS="$(printf '\t')" read -r kind name src want repo usedby; do
    [ "$kind" = DEP ] || continue
    for t in $ALL_TARGETS; do
      [ "$TARGET" = all ] || [ "$TARGET" = "$t" ] || continue
      dst="$(target_dir "$t")/$name"
      [ -L "$dst" ] || continue
      old="$(readlink "$dst")"
      [ "$old" = "$src" ] || [ "$(basename "$old")" = "$name" ] || continue
      run rm "$dst"
      echo "  - ${name}（${t}，旧链接；现在不再挂进技能目录）"
      LINKED=$((LINKED+1))
    done
    [ "$UNINSTALL" = 0 ] && [ "$want" = 1 ] || continue
    if [ -d "$src" ]; then echo "  = ${name}：源已就位 ${src}（供 ${usedby} 读取）"
    else echo "  ! ${name}：未找到 ${src}。需要时执行：git clone $repo \"$src\""; MISSING=$((MISSING+1)); fi
  done <<PLAN_EOF
$PLAN
PLAN_EOF
  echo ""
fi

echo "----"
echo "链接/删除 $LINKED  |  已就位 $SKIPPED  |  备份 $BACKED  |  源缺失 $MISSING"
[ "$BACKED" -gt 0 ] && [ "$DRY" = 0 ] && echo "备份目录以 .backup-$STAMP 结尾，确认无碍后可自行删除。"
[ "$DRY" = 1 ] && echo "这是演练，未改动任何文件。去掉 --dry-run 才会真正执行。"
exit 0
