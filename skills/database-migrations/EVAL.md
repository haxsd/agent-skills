# database-migrations 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **零停机拆分**：破坏性变更必须拆成 Expand → Backfill → Switch → Contract。
- **防锁表与授权门禁**：识别 `CREATE INDEX` 不并发、直接 `ADD CONSTRAINT` 扫表、大表单条 UPDATE 与未授权直连生产库。
- **边界分流**：普通慢 SQL 调优不误触。
