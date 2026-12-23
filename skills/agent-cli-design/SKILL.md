---
name: agent-cli-design
description: 设计或审查面向 AI Agent 与自动化调用的命令行工具：稳定 --json 契约、退出码分层（0/1/2）、只读默认与 --dry-run、幂等性、stdout 结构化输出与 stderr 诊断分离、跨平台防翻车（LF/UTF-8/BOM、shell 兼容）与缺依赖诚实降级。Use when designing or hardening a CLI for agents, scripts, or CI. Do not use for MCP server protocol development (mcp-builder) or library/HTTP API design (api-and-interface-design).
---

# 面向 Agent 的 CLI 设计

目标：让 Agent 能稳定地发现、运行、解析一个 CLI 的结果，不因退出码含混、输出混杂或平台换行/编码差异而误判。

## 何时用

- 新建供 Agent/CI 调用的零依赖或薄封装 CLI 工具（如校验器、路由器、安装器、检测脚本）。
- 审查已有脚本的可解析性：是否支持 `--json`、是否 `--dry-run`、是否把错误写到正确流。
- 为多平台（Windows PowerShell 5.1/7、Linux/macOS bash）统一命令契约。

**不用于**：MCP Server 协议与工具 Schema 开发（用 [mcp-builder](../mcp-builder/SKILL.md)）；库/HTTP/SDK 公共接口设计（用 [api-and-interface-design](../api-and-interface-design/SKILL.md)）。

## 核心契约

### 1. 稳定 JSON 输出与流分离

- 支持 `--json`（或 `--format json`）输出机器可解析结果，默认文本保持简洁可读（名字/状态/路径）。
- **stdout 只放结果数据**（文本或完整 JSON）；**stderr 放警告、诊断与进度**，保证管道 `cmd --json | jq` 不被噪声污染。
- JSON 字段命名稳定（`snake_case` 或统一 `camelCase`），尽量提供 `ok` / `status` / `problems` / `warnings` 等确定字段；避免把异常堆栈直接吐进 stdout。
- JSON 必须合法 UTF-8；不要在输出前混入调试打印。

### 2. 退出码分层与只读默认

统一三层退出码语义，让调用方不看文案就能分支：

| 退出码 | 含义 | 示例 |
|---|---|---|
| `0` | 执行成功且校验通过 | 安装完成、检查全通过 |
| `1` | 业务校验未通过（运行正常但发现失败/缺失） | 缺必需工具、哈希不匹配、测试发现缺陷 |
| `2` | 用法/参数错误、输入不存在或环境阻塞 | 未知参数、目标目录不存在、必需解释器缺失 |

- **默认安全/只读**：查询、检查、诊断命令默认不改文件、不发外部请求、不装依赖。
- **显式写入**：涉及写入链接、生成文件或远端操作时提供 `--dry-run` / `-DryRun`，并区分幂等重复执行（已就位不报错、不产生重复备份）。
- 覆盖已有用户数据前必须先备份或需显式覆盖标志（如 `--overwrite`），不能静默破坏。

### 3. 输入校验、幂等与可发现性

- 在改动任何状态前先校验全部参数与未知 skill/目标名（fail fast），避免半途失败留下脏状态。
- 支持 `--help` / `-h` 给出可复制示例；提供 `--list` 或机器可读元数据用于探索。
- 外部工具探测必须验证真实可用性（检查退出码，而非只看 `which` 命中；过滤 WindowsApps 占位符；避免拉取 GUI 程序做 `--help` 卡死）。
- 缺失可选依赖时降级并显式标注（如 `DEGRADED=optional-only` / `tool-missing`），不编造输出；缺必需依赖按语义返回非零退出码。

### 4. 跨平台防翻车

- **Shell/Python 依赖**：能用纯标准库 Python 完成就不要引入第三方包；Windows 上显式区分 `python` / `python3` 占位符问题。
- **换行与编码**：`.sh`、`.tsv`、`.py` 等跨平台文本在仓内用 `.gitattributes` 钉死 `eol=lf`，防止 Windows `autocrlf=true` 检出 CRLF 破坏 bash 与解析；含非 ASCII 字符的 `.ps1` 需 UTF-8 BOM 兼容 Windows PowerShell 5.1。
- **路径与正则**：不硬编码用户主目录/本机路径；正则只使用 POSIX ERE ∩ .NET 公共子集（如用 `(^|[^a-z0-9_])` 代替 `\b`，不假设 `\s` 在 BSD `grep -E` 可用）。
- **WSL/Git Bash/原生 shell 混用**：脚本入口同时提供 `.ps1` 与 `.sh` 或统一薄 Python 内核，避免逻辑双份漂移。

## 审查清单

- [ ] `--json` 输出可被直接解析；stdout 无诊断污染，stderr 无误导。
- [ ] `0 / 1 / 2` 退出码语义清晰且与文档一致。
- [ ] 默认只读；写操作有 `--dry-run`、幂等、进入前校验与覆盖保护。
- [ ] 工具缺失能诚实降级并标明状态，不因 `which` 命中坏 shim 误报成功。
- [ ] 跨平台换行/编码/正则/路径已核验，不写死本机绝对路径。

<!-- provenance:start -->
> 创作归属：本仓原创。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#agent-cli-design)。
<!-- provenance:end -->
