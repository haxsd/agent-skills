---
name: release-engineering
description: 软件发版工程：遵循“实测确认 → 精确提交 CI 全绿 → 打 tag/发布”硬顺序，判定 SemVer 版本、基于真实提交生成 Changelog、同步多处版本号、核验发布产物与敏感信息卫生。Use when cutting a release, bumping a version, writing changelogs, or creating a git tag/release. Do not use for routine PR merge/cleanup (finishing-a-development-branch) or fixing red CI (gh-fix-ci).
---

# 发版工程

目标：让每次对外发布都可复现、可追溯、可撤回，避免“本地没测完就推 tag”或 Changelog 与真实代码漂移。

## 何时用

- 准备切新版本号（`x.y.z`）、生成 `CHANGELOG.md`/Release Notes、打 Git tag 或创建 GitHub Release。
- 跨多文件/多包同步版本号，或发版前检查公开产物与秘密卫生。

**不用于**：日常分支收尾、worktree 清理与 PR 合并（用 [finishing-a-development-branch](../finishing-a-development-branch/SKILL.md)）；CI 变红后的根因定位与修复（用 [gh-fix-ci](../gh-fix-ci/SKILL.md)）。

## 核心原则

### 1. 发版硬顺序

任何一步不结实，不进入下一步：

1. **实测确认**：在目标提交上实际跑完目标平台测试/构建/关键冒烟，记录真实命令与输出；未测设备/平台如实标注。
2. **工作区干净与精确提交**：只包含本次发版改动，排除临时文件、内部笔记与本地配置；提交信息不含账号/本机路径/真实样本。
3. **推送并确认 CI 全绿**：推送目标分支，等全部必需检查（含跨平台矩阵）通过；CI 未全绿**绝不**打 tag。
4. **打 tag 与发布**：针对已验证的精确提交创建带注释 tag（如 `vX.Y.Z`）并推送；产物校验（哈希/附件）后再建 Release。

### 2. SemVer 判定与 Changelog 真实性

- **主版本（major）**：不兼容 API/CLI/配置/文件格式/路由约定变更。
- **次版本（minor）**：向后兼容的新能力、新技能/新模块、新 preset 或新命令。
- **修订（patch）**：向后兼容缺陷修复、文档/测试/CI 修补，无破坏性行为改变。
- 0.x 阶段破坏性变更需在 Release Notes 显式标明；若项目已有既有版本策略，按项目约定优先。
- **Changelog 必须来自真实差异**：以 `git log <last-tag>..HEAD` 与 `git diff --stat` 为唯一事实源，只归纳实际发生的改动；禁止把计划中但未合入的内容写进发布说明，也不夸大验证程度。

### 3. 多处版本号与产物卫生

- 发版前全局搜索版本号引用点（`VERSION`、`manifest.json`、`package.json`、`pyproject.toml`、脚本常量、徽章/文档），统一核对一致。
- 检查打包/发布产物（dist、压缩包、生成文档）不含：`.env`、密钥、本机绝对路径、私有记录仓链接、被禁入的内部路径（以各仓 `AGENTS.md` 为准）。
- 归档/交付前确认 tag 指向的 SHA 与 CI 通过过的 SHA 完全一致（不是后来的未验证提交）。

### 4. 失败与撤回策略

- CI 失败：修完重新跑绿再发，**不**在失败提交上强推 tag。
- 已推送 tag 发现严重漏测：默认发布新补丁版修复并标记旧版弃用；避免静默改写公开已发布 tag（除非团队明确允许强推并已通知下游）。
- 发布后记录：tag、commit SHA、CI 链接、产物哈希/校验结果、已知未测项与回滚方法。

## 授权与安全边界

- 打 tag、创建发布或推送需要用户明确授权；`--dry-run` / 只读检查不改变远端状态。
- 不包含或上传凭据、内部审查记录、真实客户数据；未经授权不删旧 Release 或强推覆盖历史 tag。
- 实际命令走不通或 CI 尚未完成时，明确报告阻塞点，不谎称已发布。

<!-- provenance:start -->
> 创作归属：本仓原创。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#release-engineering)。
<!-- provenance:end -->
