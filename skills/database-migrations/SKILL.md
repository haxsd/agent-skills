---
name: database-migrations
description: 设计或审查数据库 Schema 变更与数据迁移，确保零停机、防锁表、向后兼容与可回滚：Expand-and-Contract、CONCURRENTLY/NOT VALID 约束、大表分批回填、滚动发布兼容与回滚验证。Use when writing or reviewing SQL migrations, schema changes, backfills, or rolling out DB changes to production. Do not use for general query tuning or RLS best practices (supabase-postgres-best-practices).
---

# 数据库迁移安全

目标：在应用持续读写旧数据的前提下安全演进 Schema，避免锁表事故、发布中途崩溃与不可逆数据丢失。

## 何时用

- 编写、审查或上线任何 DDL/数据回填迁移（PostgreSQL、MySQL、SQLite 等）。
- 重命名/删除列或表、更换类型、加唯一/外键约束、大表加索引或改默认值。
- 滚动发布期间需要旧版本与新版本应用同时正常工作。

**不用于**：日常查询优化、索引选型与 Postgres RLS 策略设计（用 [supabase-postgres-best-practices](../supabase-postgres-best-practices/SKILL.md)）；通用 API 兼容契约（用 [api-and-interface-design](../api-and-interface-design/SKILL.md)）。

## 核心原则

1. **先向后兼容，再切读写，最后清理**：任何时刻代码回滚或新旧实例并存都不能崩。
2. **拿不准就分次发布**：不要在一个 PR/一次性迁移里把 Schema、数据回填和代码切换全做完。
3. **生产执行前必须授权**：生成迁移脚本不等于获准在生产/共享库执行；只读审查默认不连库。
4. **DDL 的锁不能猜**：依赖具体引擎与版本，必须写出锁级别与验证方式。

## 推荐流程

### 1. Expand-and-Contract：任何破坏性变更都拆成多步

以“重命名列 `old_name` → `new_name`”为例，拆成独立可回滚发布：

1. **Expand（只加兼容）**：新增可空列 `new_name`（或带安全默认），不改删旧列；旧代码继续跑。
2. **Dual-write / Backfill（双写与回填）**：应用同时写新旧列、读旧列或按新旧回退；后台分批把历史数据填到 `new_name`，可重入、可暂停。
3. **Switch reads（切读）**：验证新旧一致后，应用改读 `new_name`（保留回滚开关）。
4. **Contract（下线清理）**：确认无旧实例且观察期过后，再另起迁移删旧列/旧索引。

同理：**先加表/加列再删旧结构**；删列/删表至少滞后一个完整发布周期并确认无回滚需求。

### 2. 防锁表 DDL 与大表回填

- **PostgreSQL 常见防锁动作**：
  - 建索引用 `CREATE INDEX CONCURRENTLY`（不能在事务块内执行，失败会留 `INVALID` 索引，需显式清理或 `REINDEX`）。
  - 加外键/检查约束先用 `NOT VALID` 只约束新写入，再 `VALIDATE CONSTRAINT` 验证存量（后者锁较轻但仍有扫描成本）。
  - 大表加列：现代 Postgres（11+）常量默认值是元数据级，但仍需确认版本；避免 volatile 默认值或 `ALTER TYPE` 在无兼容迁移下直接重写整表。
  - 设短 `lock_timeout`（如 `SET lock_timeout = '2s'`）与有界重试，避免迁移排队把线上查询全堵死。
- **MySQL / SQLite**：注意 `ALGORITHM=INPLACE/INSTANT` 支持矩阵；SQLite 重建表要评估写锁窗口与兼容性。
- **大表回填**：按主键/时间游标分批（如 `WHERE id > ? ORDER BY id LIMIT N`），每批独立提交、记录进度、可重跑幂等；禁止一条 `UPDATE` 全表重写。
- **锁竞争**：线上峰值避开大扫描；回填用限速与退避，监控复制延迟与锁等待。

### 3. 迁移脚本纪律

- 迁移文件**只进不改**（已执行过的迁移被改写会导致环境漂移）；回滚优先给“独立补偿迁移”而非只依赖破坏性 down 脚本。
- 非空约束/唯一约束先确认回填完毕、无重复脏值，再加约束；不要赌线上数据干净。
- 所有 DDL 显式考虑超时与事务行为（有的引擎 DDL 可回滚，有的隐式提交）。
- 预发/本地用真实量级或至少代表性数据演练升级→回滚→再升级。

### 4. 验证与回滚检查

- 升级前：备份/快照确认（或明确指出由运维执行）；确认当前数据不满足约束时如何处理。
- 升级后：校验脚本（行数、空值率、新旧列一致性、索引有效性 `
  ind(isvalid, indisready)`）。
- 回滚：写明应用回滚与数据库回滚各自边界；对于 Contract 之后的删列，明确说明“不可逆”或依赖备份恢复。
- 输出变更卡片：目标表、锁风险、执行顺序、耗时段、验证 SQL、回滚方案与需授权项。

## 诚实降级与安全边界

- 无数据库连接时只做静态 SQL 审查与风险推演，标明“未在真实库执行”。
- 不连接生产/未授权数据库、不自动执行迁移或回填；未指定引擎/版本时先确认或标注按 PostgreSQL 假设。

<!-- provenance:start -->
> 创作归属：本仓原创。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#database-migrations)。
<!-- provenance:end -->
