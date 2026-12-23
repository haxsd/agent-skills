# observability-and-logging 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **低基数与关联性**：统一 `request_id`/`trace_id`，拦住高基数 metric label。
- **日志脱敏**：拦住明文 token/Cookie/PII 落入结构化日志。
- **边界分流**：已有 bug 定位和性能剖析不误触。
