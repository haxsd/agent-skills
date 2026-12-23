---
name: observability-and-logging
description: 设计或审查可观测性与结构化日志：统一 request_id/trace_id 关联、OpenTelemetry Trace/Metric/Log 分工、避免高基数指标标签、日志/追踪脱敏 PII 与凭据、面向症状的 SLI/SLO 告警。Use when adding structured logging, tracing, metrics, or alerting to a service. Do not use for debugging an existing bug (systematic-debugging) or profiling bottlenecks (performance-optimization).
---

# 可观测性与结构化日志

目标：线上出问题时能用最少字段快速回答“哪次请求、哪一段调用、影响了多少用户”，而不是靠满屏纯文本日志猜。

## 何时用

- 给新服务/新接口补齐结构化日志、请求链路追踪、核心指标或健康检查。
- 审查日志是否泄露密钥/PII、是否打不开，或指标是否引发高基数成本爆炸。
- 设计面向可行动症状的告警与 SLI/SLO。

**不用于**：已出故障的根因排查（用 [systematic-debugging](../systematic-debugging/SKILL.md)）；性能瓶颈定位与优化（用 [performance-optimization](../performance-optimization/SKILL.md)）。

## 核心原则

### 1. 三支柱分工清楚

| 信号 | 回答的问题 | 典型用途 |
|---|---|---|
| **Logs（日志）** | 这次具体发生了什么事件？ | 错误详情、审计动作、关键业务状态变化 |
| **Metrics（指标）** | 聚合趋势和是否越线？ | 延迟 p95/p99、错误率、吞吐、饱和度、告警 |
| **Traces（追踪）** | 请求时间花在哪一段调用？ | 跨服务/DB/外部 API 的 span 拆分与慢点定位 |

最低接入契约：所有日志、trace span、错误上报共享同一组关联 ID（`request_id`、`trace_id`、必要时 `tenant_id` 脱敏/哈希）。

### 2. 指标与高基数陷阱

- 优先 RED（Rate、Errors、Duration）与 USE（Utilization、Saturation、Errors）黄金指标。
- **严禁把高基数/无界值作为 metric label**：`user_id`、`email`、`request_id`、完整 URL 路径/查询串、异常消息原文、自由文本。把它们留在日志或 trace 属性里。
- URL 指标只保留路由模板（如 `/orders/:id`），不要写 `/orders/12345`；错误码限制到有限集合。
- 直方图分桶按延迟预算设置，避免无意义全量桶；标签命名统一 `snake_case`、小写、有限枚举。

### 3. 结构化日志与脱敏

- 生产输出单行 JSON（或稳定键值结构）到 stdout/stderr，把机器元数据（timestamp、level、service、env、request_id、trace_id）放固定顶层字段；避免手拼非结构化字符串。
- 日志级别纪律：`ERROR` 只给需要行动或影响请求的失败；`WARN` 给可恢复降级；`INFO` 不刷循环内逐条噪声；`DEBUG` 默认关闭。
- **凭据与敏感字段一律不进日志**：`Authorization`、`Cookie`、`password`、`token`、`api_key`、私钥、完整卡号/身份证、原始请求体。用字段级白名单输出，而不是只靠全局正则事后遮盖。
- 异常记录保留错误类型、错误码与栈摘要，避免把完整环境变量或大对象序列化进日志。

### 4. 告警与 SLO

- 告警必须对应**用户可感知症状或明确预算燃烧**（如错误率、延迟超标、队列积压），而不是单次 CPU 抖动或单条 5xx。
- 每个告警附：触发条件、影响面、第一排查入口（对应仪表盘/日志查询/runbook）、降级或回滚手法。
- 短期突发用持续窗口/for 条件抑制毛刺；区分 page（立即叫人）与 ticket（工作时间处理）。

## 交付检查清单

- [ ] 日志为结构化输出，含 `request_id`/`trace_id` 统一关联键。
- [ ] 日志与追踪字段经脱敏或白名单，不含密钥、Cookie、PII 原文。
- [ ] Metric label 全部有界、低基数，无 `user_id`/原始 URL/异常原文。
- [ ] 关键路径有可定位慢点的 span/分段耗时与基本错误率/延迟指标。
- [ ] 告警指向可行动症状与第一排查入口，无刷屏噪声；未验证项如实标明。

<!-- provenance:start -->
> 创作归属：本仓原创。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#observability-and-logging)。
<!-- provenance:end -->
