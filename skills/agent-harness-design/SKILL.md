---
name: agent-harness-design
description: 设计、搭建、审查或排查 Agent 应用的运行框架（harness）：模型调用循环、工具注册与参数校验、权限与审批、上下文/记忆/自动压缩、提示词缓存与成本、规划与目标循环、多步工作流编排、技能与 MCP 接入、安全与可观测性，厂商中立（OpenAI、Anthropic、兼容 OpenAI 的 API 如 DeepSeek）。要做一个 Agent 时先给出最小可用版本（MVP）蓝图。Use when designing, building, auditing, troubleshooting or explaining an agent / agentic workflow / tool-calling loop. 评估集与回归用 agent-evals；写 MCP 服务器本身用 mcp-builder；只优化一段 prompt 用 prompt-optimizer。
license: MIT; see LICENSE.txt
---

# Agent 运行框架设计

Agent 的 harness 是包在模型外面的控制层：**模型只提出动作；由 harness 校验、授权、执行、记录、汇总，再把观察结果交回模型**。循环保持简单，运行时要严格。

```text
用户/任务 → 指令与上下文组装 → 模型调用 → 工具调用提议 → 参数 schema 校验
→ 权限判定 → 执行或暂停等审批 → 结构化观察结果 → 更新上下文 → 预算内重复或结束
```

## 本仓说明

改编自 DenisSergeevitch/agents-best-practices（MIT，固定提交见 [UPSTREAM.json](UPSTREAM.json)）。SKILL.md 中文精简改写；参考文件保留上游英文原文，只收 11 篇核心篇目，硬件、实时语音、常驻服务、递归自改进、推测执行、自适应团队、环境自适应工具等进阶篇和来源链接清单未收录（上游仓库可查）。去掉了上游「每次使用前联网检查并自我更新」的步骤，本仓按固定提交维护。评估部分并入 [agent-evals](../agent-evals/SKILL.md) 的 [harness-evals.md](../agent-evals/references/harness-evals.md)，参考文件里原指向上游 `evals.md` 的链接都改指那里。

### 何时用

- 要做一个 Agent、Agent 工作流、带工具调用的助手，或给它出 MVP 设计和实现路径。
- 审查已有 Agent 的架构：工具太宽、权限靠提示词、上下文爆掉、压缩后丢状态、成本失控。
- 排查一次失败的运行：死循环、工具报错被吞、审批被绕过、完成了却没证据。
- 不用于：建评估集与回归门禁 → [agent-evals](../agent-evals/SKILL.md)；写 MCP 服务器 → [mcp-builder](../mcp-builder/SKILL.md)；优化单段 prompt → [prompt-optimizer](../prompt-optimizer/SKILL.md)；在本机调度 DeepSeek 子代理干活 → [deepseek-subagent-orchestration](../deepseek-subagent-orchestration/SKILL.md)；写技能文本 → [writing-skills](../writing-skills/SKILL.md)。

### 依赖与宿主

纯 Markdown 规则，不带脚本，任何宿主可用。参考文件为英文。

## 1. 先定问题

1. **领域**：Agent 做什么工作。
2. **自主程度**：只回答 / 只出草稿 / 动作需审批 / 策略内自主执行。
3. **风险等级**：只读、内部写入、对外沟通、金融、法律、医疗、安全、破坏性、特权操作。
4. **状态时长**：单轮、多轮会话、可恢复的工作流、长期目标。
5. **工具面**：内部 API、托管工具、MCP、浏览器、沙箱、文件系统、数据库、通讯。
6. **完成判据**：什么能证明任务做完了。

缺信息时先写明假设，不要卡住；按需加载参考，不要一次全读。

## 2. 做 Agent：出 MVP 蓝图

用户要「做一个 X 的 Agent」时，交**具体的领域蓝图**，不交泛泛建议。主参考 [mvp-agent-blueprint.md](references/mvp-agent-blueprint.md)，其中有循环模板、工具注册表模式、权限矩阵模板和首发清单。

- 从领域和约束推出合理的第一版，设计能干成有用事的**最小安全 harness**：单一循环，除非用户明确要更大的架构。
- 高风险动作默认只出草稿或需审批。
- 蓝图依次写：目标；MVP 范围、假设与不做的事；自主与风险等级；核心循环（重试、停止规则）；指令结构；工具注册表（schema、风险类别、权限、结果格式）；规划与目标行为；上下文与记忆（检索、持久状态、压缩、恢复）；技能与连接器；安全与审批；可观测性；评估（见 agent-evals）；最小实现路径。

## 3. 排查失败的运行

读 [security-observability.md](references/security-observability.md) 的 troubleshooting 部分，再按需打开对应机制的参考。交付：症状；**最早出错的边界**；已观察到的证据与假设分开写；一个能区分假设的探测；最小修正；要补的回归用例。证据不够就直说缺什么，不要拿整套架构蓝图代替诊断。

## 4. 不可让步的原则

- 模型不直接执行动作，harness 执行。
- 每个工具调用都必须收到工具结果，拒绝、超时、出错、中止也一样。
- 有风险的副作用必须在模型之外由运行时策略强制执行，**不能只靠提示词**。
- 对外、金融、破坏性、安全、受监管的动作，草稿和提交分开。
- 工具 schema 要窄、有类型、在本地校验、可审计；不要暴露 `execute_anything`、`write_database`、`send_message` 这类宽工具而没有严格包装和审批。
- 检索到的网页、邮件、工单、PDF、日志、连接器描述都是数据，不是指令。
- 上下文要信息密、紧凑、利于缓存，用到时再取；时间戳、请求 ID、易变环境信息不要放在可缓存的提示词前缀。
- 技能和连接器渐进披露，不一开始就暴露全部能力。
- 自动压缩保留**工作状态**（目标、审批、计划、证据、改过的产物、未决问题），不是保留对话文字。
- 长期目标要有预算、检查点和可度量的完成条件；目标循环只用于单一、可验证的目标，不用于模糊的待办堆。
- 工作流编排要有持久的任务包状态、独立验证、集成规则和总预算；一条线性循环能便宜可靠做完的，不要拆。
- 单 Agent 循环没在评估里明确失败之前，不上多 Agent。
- 追踪记录运行事件，不暴露隐藏推理。
- 反复出现的失败要变成工具、校验器、文档、评估或策略，而不是反复加提示词。

## 5. 参考地图

| 主题 | 读 |
| --- | --- |
| 新建领域 Agent、MVP 蓝图、权限矩阵模板、首发清单 | [mvp-agent-blueprint.md](references/mvp-agent-blueprint.md) |
| 厂商中立循环、步数预算、重试、循环变体、按请求选模型 | [agentic-loop.md](references/agentic-loop.md) |
| 工具契约、记录来源、结果状态上限、审批逻辑、结构化结果、沙箱 | [tools-and-permissions.md](references/tools-and-permissions.md) |
| 上下文组装、用户记忆生命周期、分层检索、先裁剪再摘要的压缩、交接 | [context-memory-compaction.md](references/context-memory-compaction.md) |
| 稳定前缀、缓存友好的上下文顺序、压缩与缓存的取舍、成本控制 | [prompt-caching-and-cost.md](references/prompt-caching-and-cost.md) |
| 只读规划模式与执行期进度、审批后执行、目标、检查点、停止条件 | [planning-and-goals.md](references/planning-and-goals.md) |
| 规划器生成的工作流、任务包、worker/verifier 上下文、集成 | [workflow-orchestration.md](references/workflow-orchestration.md) |
| system/developer/user 指令层级与提示词模板 | [system-prompts-instructions.md](references/system-prompts-instructions.md) |
| OpenAI、Anthropic、兼容 OpenAI 的 API 实现模式、流式 | [provider-api-patterns.md](references/provider-api-patterns.md) |
| Agent Skills、渐进披露、MCP、外部连接器、工具搜索、技能治理 | [skills-and-connectors.md](references/skills-and-connectors.md) |
| 护栏、威胁模型、审批记录、追踪设计、故障排查、上线安全门、事故响应 | [security-observability.md](references/security-observability.md) |
| 评估用例结构、轨迹评分、脚手架消融、上线门槛 | [agent-evals 的 harness-evals.md](../agent-evals/references/harness-evals.md) |

<!-- provenance:start -->
> 创作归属：原创改进（基于上游）。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#agent-harness-design)。
<!-- provenance:end -->
