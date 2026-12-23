# 三仓生态与规则分层

本仓与另外两个独立仓库组成一套分层 AI Agent 工具链，各自保持独立发布节奏与最小依赖：

```text
┌─────────────────────────── agent-skills (本仓) ───────────────────────────┐
│  15 项核心集常驻 + skill-discovery (discover.py) 按需检索其余 49 项启用技能 │
│  来源/风险治理：audit_skills.py + skill-scanner + records-guard            │
└──────────────────┬──────────────────────────────────────┬─────────────────┘
                   │ link=true (external.json)            │ link=false (只读依赖)
                   ▼                                      ▼
    toolkit-map (独立仓库)                   reverse-skills (独立仓库)
    按 21 种项目声明返回已验证绝对路径         授权硬门 + 路由 + 证据标签 + 降级
    CLI / MCP（零依赖 Node 内核）             triage / android-apk / js / binary
                   ▲                                      │
                   └─────── 可选只读回退查询（TOOLKIT_MAP_ROOT / PATH）───┘
```

- [toolkit-map](https://github.com/haxsd/toolkit-map)：发现本机已验证工具绝对路径，隔离宿主私有运行时。
- [reverse-skills](https://github.com/haxsd/reverse-skills)：高敏感逆向专项包，物理隔离（`link: false`），仅由 `skills/reverse-skill/` 薄入口按 `REVERSE_SKILL_ROOT` 或 `~/tools/reverse-skills` 读取。

## 哪些纪律更适合放进宿主全局 Rules / Hooks

技能（`SKILL.md`）依赖宿主在特定任务上按 `description` 命中加载，存在天然漏触风险。下面两类高频纪律建议同时写入宿主的常驻规则文件（如 `AGENTS.md` / `CLAUDE.md` / `~/.cursor/rules/`）或 Hooks，而不是仅依赖单次技能触发：

- **后台命令等待纪律**（`waiting-and-async`）：无并行任务时直接结束回合等待通知，不轮询或 `sleep`。
- **令牌效率规则**（`shared/token-efficiency-rules.md`）：批量读改、限制 noisy 日志、及时交接上下文。

可直接粘贴到宿主全局规则的精简片段见 [shared/host-rules-snippet.md](../../shared/host-rules-snippet.md)。

日常流程技能（需求分流、最小改动、调试、测试、审查、交付）留在 `presets.core`；领域技能留在仓库，由 `skill-discovery` 的 `scripts/discover.py` 按需检索。
