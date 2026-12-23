# 安装与外部技能

仓库是收藏集，不要求全部安装。推荐两种用法配合：

- **常驻核心集**：安装 `manifest.json` 里的 `presets.core`，覆盖日常编码流程。
- **按需使用**：其余技能留在仓库，由 `skill-discovery` 检索后直接读取 `SKILL.md`，或临时 `-Only` 安装。

Windows 用 `install.ps1`（目录联接），Linux / macOS 用 `install.sh`（符号链接，需要 bash 和 python3）。两者读同一份 `manifest.json` / `external.json`，目标目录相同：`~/.agents/skills`、`~/.cursor/skills`、`~/.devin/skills`、`~/.claude/skills`、`~/.codex/skills`，共用资源在 `~/tools/shared`。仓库保存内容，平台目录只放链接。现有真实目录会先备份；卸载只删除指向本仓库或已登记外部源的联接，保留真实内容。

## 默认：核心集

不带参数就安装核心集（等同 `-Preset core` / `--preset core`）。从仓库根目录执行，先演练：

```powershell
.\install.ps1 -DryRun
.\install.ps1
```

```bash
./install.sh --dry-run
./install.sh
./install.sh --list        # 查看 presets 与全部启用技能
```

`core` 当前包含 15 项：`requirement-understanding`、`systematic-debugging`、`test-driven-development`、`writing-plans`、`execute-plan`、`minimal-change`、`code-review`、`finishing-a-development-branch`、`gh-fix-ci`、`windows-powershell-safe`、`env-doctor`、`waiting-and-async`、`toolkit-map`、`reverse-skill`、`skill-discovery`。

全量安装要显式指定：`.\install.ps1 -Preset all` / `./install.sh --preset all`。`-Preset` 与 `-Only` 互斥；`presets` 只是推荐组合，实际落到哪些平台仍由各技能的 `defaultTargets` 决定。核心集适合作为新机器的默认安装，不再全量挂载几十个领域技能。

除 `core` 和 `all` 外，还提供 5 个可选场景组合：`core-posix`（不含 `windows-powershell-safe`）、`office`、`frontend`、`backend`、`security`（可用 `./install.sh --list` 查看全部成员）。

## 按需安装与检索

任务需要核心集之外的能力时，先让 `skill-discovery` 检索：

1. 运行 `python skills/skill-discovery/scripts/discover.py "<关键词>"`（支持中英同义词、`--category`、`--list-categories`、`--json`），或读 `docs/catalog.md` 的分类表（设计类另见[设计选型指南](design-routing.md)）。
2. 只读命中的 `skills/<name>/SKILL.md`，不读整个仓库。

确认会反复使用后，再单独安装：

```powershell
.\install.ps1 -Only pdf-toolkit -DryRun
.\install.ps1 -Only pdf-toolkit
.\install.ps1 -Only docx,xlsx,pptx
```

```bash
./install.sh --only pdf-toolkit --dry-run
./install.sh --only docx,xlsx,pptx
```

引入外部技能前先按需读 [skill-scanner](../../skills/skill-scanner/SKILL.md) 做只读风险扫描；它不在核心集里，由 `skill-discovery` 检索到。

`skill-discovery` 先解析自身联接找到仓库（按核心集安装后无需配置），再依次试环境变量 `AGENTSKILLS_ROOT` 和 `Desktop`、`Projects`、用户目录下的 `agentskills` / `agent-skills`。直接从仓库读取而未安装时，如果都不匹配，设置环境变量，或直接告诉 agent 实际路径。

## 安装器行为

`manifest.json` 是安装目标的权威来源。`agents` 通用组展开到 agents/cursor/devin/claude；Codex 专属项默认只到 codex。显式 `-Target` / `--target` 覆盖默认目标；如需挂载到自定义宿主或项目目录，使用 `-TargetDir <路径>` / `--target-dir <路径>`（与显式 `-Target` / `--target` 互斥）。`-Only` 同时限制库内和外部技能；`-Preset all`，或安装范围包含 `xlsx`、`docx`、`pptx`、`token-efficient-workflow` 任一，时才会联接 `shared/`；只安装其他技能时不联接。未知名称在改动之前报错。

卸载只删除指向本仓库或已登记外部源的链接，每个平台目录都会检查；不带 `-Only` / `-Preset` 时删除全部本仓库链接：

```powershell
.\install.ps1 -Uninstall -DryRun
.\install.ps1 -Only pdf-toolkit -Uninstall
```

```bash
./install.sh --uninstall --dry-run
./install.sh --only pdf-toolkit --uninstall
```

## 外部技能

toolkit-map 独立维护，仅在 `external.json` 登记，不把副本并入此仓库。默认路径是 `%USERPROFILE%\Projects\toolkit-map`，请按实际源目录配置；源不存在时会报告并跳过，不会自动下载。

reverse-skills 是另一种登记：`"link": false` 的只读依赖。它不挂进任何技能目录，由核心集里的 `reverse-skill` 入口按 `REVERSE_SKILL_ROOT` 或 `~/tools/reverse-skills` 读取。需要逆向时自己 clone 一次：

```bash
git clone https://github.com/haxsd/reverse-skills.git ~/tools/reverse-skills
```

安装 `reverse-skill` 时，安装器会检查这个目录：存在就报「源已就位」，缺失就打印上面的 clone 命令，不自动下载。旧版本安装器曾把 reverse-skills 挂成 `~/.agents/skills/reverse-skills` 等链接；现在每次安装或卸载都会删掉这些旧链接（只删链接，不动 `~/tools/reverse-skills` 和真实目录）。

`path` 支持绝对路径、仓库相对路径、`%ENV%` 环境变量；`install.sh` 把 `%USERPROFILE%` 换成 `$HOME`，反斜杠换成 `/`。例如：

```json
{"name":"toolkit-map","path":"%TOOLKIT_MAP_ROOT%","targets":["agents","cursor","devin","claude"]}
```

先在当前 PowerShell 中设置该环境变量为已确认的源目录，再演练。源和目标相同会直接保留目录，避免把技能源搬进备份后建立坏联接。本机如需覆盖外部源路径而不污染仓库状态，可在仓库根目录创建已 gitignore 的 `external.local.json`（按 `name` 覆盖 `external.json` 同名项）。需常驻的全局纪律（等待、PowerShell 5.1、输出效率）可直接参考 [shared/host-rules-snippet.md](../../shared/host-rules-snippet.md)。

## DeepSeek 凭据

安装 skill 后，按 [API 助手配置](../../skills/deepseek-subagent-orchestration/references/api-workers.md) 配置自己的凭据。常规有界委派优先使用 API 路线；`deepseek-subagents` 是需要 Codex CLI 进程和完整本机工具链时的显式高级路线。两条路线不要同时用于同一工作块。主对话 GPT 不切换；本机的全局规则和 DPAPI 密文不由这个仓库分发。其他机器需要自己的配置。
