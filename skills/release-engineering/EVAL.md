# release-engineering 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **发版顺序**：未实测或 CI 未全绿时拒绝打 tag；不在未验证提交上发布。
- **版本与 Changelog 真实性**：正确判定 SemVer，且只写真实提交差异。
- **边界分流**：普通 PR 合并/分支清理不误触。
