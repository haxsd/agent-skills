# 来源与署名

本仓库公开维护技能集合。每项技能分别标注创作归属、上游来源和许可；本仓库的改进不改变上游作品的署名与许可要求。

- **第三方引入**：来源于第三方，主要保留其内容；格式、路径或安装适配不宣称整项原创。
- **本仓原创**：本仓独立编写的技能文本或工具；调用外部工具不等于复制该工具，依赖单独列出。
- **原创改进（基于上游）**：本仓贡献新的流程、实现或测试，同时列出所基于的上游。原创声明仅覆盖本仓贡献。
- **待核验**：证据暂不足以确认原作者、确切版本或许可；保留已知线索，不默认视作原创。

创作归属与许可核验是两回事。公开可读、免费下载或市场同名条目均不等于再分发授权。历史内容未确认的版本或许可明确标为待核验；本次来源标注不构成全仓授权认证。

机器可读的单一登记为 [skill-provenance.json](docs/sources/skill-provenance.json)；已有固定版本继续保存在各项 `UPSTREAM.json`。本文件及各入口来源提示由 `scripts/audit_skills.py` 生成。

## requirement-understanding

[requirement-understanding](skills/requirement-understanding/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/brainstorming)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Trail of Bits](https://github.com/trailofbits/skills)；许可：待核验；收录版本：待核验。
- 来源：[Matt Pocock](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/grilling)；许可：MIT（仅拷问模式的思路参考）；收录版本：4ae2317ddb22b046e26455e4f9c9b3aaaf62212d。

本仓贡献：
- 本仓编写中文需求入口，合并复杂度分流、最少关键问题、方案权衡和规格审查参考。
- 已迁入 spike 可行性验证路径和“只有图形比文字更清楚时才提供视觉选项”的按需判断。
- 2026-11-03 新增拷问模式：参考 grilling 的决策树前沿逐轮追问，中文独立改写并与既有追问规则衔接。

原入口为本地编写；当前目录已吸收归档技能的流程与资源，因此按原创改进标注。

## brainstorming

[brainstorming](archive/skills/brainstorming/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/brainstorming)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

归档保留上游设计流程和视觉辅助资源；本地整理不改变原始归属。

## writing-plans

[writing-plans](skills/writing-plans/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/writing-plans)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Google](https://github.com/google/elephant-goldfish-model/tree/41e31c5b748f8cfabd3a4c8030c2a5c6b8dbffaf)；许可：Apache-2.0（上游已核验）；收录版本：41e31c5b748f8cfabd3a4c8030c2a5c6b8dbffaf。

本仓贡献：
- 按可独立验收的交付物拆分计划，维护接口、依赖、规格覆盖和本地审查模板。
- 重写为证据驱动流程，移除预写完整代码、固定 2–5 分钟步骤、强制逐步提交和固定 docs/plans 默认；落盘遵守项目规则，已有执行授权不重复询问。
- 2026-12-03 新增交付前新读者复述检验与零决策检查，审查模板同步加入复述和零决策两项。

## executing-plans

[executing-plans](archive/skills/executing-plans/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/executing-plans)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

归档的顺序执行流程，当前能力已合入 execute-plan。

## execute-plan

[execute-plan](skills/execute-plan/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/subagent-driven-development)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/executing-plans)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

本仓贡献：
- 统一顺序执行与委派入口，维护任务账本、审查包和工作区辅助脚本。
- 按当前宿主能力适配代理调用，保留恢复执行与成果保护规则。

## parallel-agents

[parallel-agents](skills/parallel-agents/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/dispatching-parallel-agents)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

本仓贡献：
- 本仓中文重写，区分独立任务并发与同一问题多方案试验，明确隔离和成果整合。
- 移除宿主专用角色名和“同一条消息即并发”的假设；增加能力探测、写入归属矩阵、隔离降级、预声明判据和成果保留边界。

## deepseek-subagent-orchestration

[deepseek-subagent-orchestration](skills/deepseek-subagent-orchestration/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 独立实现外部 DeepSeek API 工具循环、限定文件权限、命名检查、凭据保护及回归测试。

## env-doctor

[env-doctor](skills/env-doctor/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[JustHandled Labs（历史入口署名）](https://github.com/search?q=%22env-doctor%22+%22JustHandled%22&type=code)；许可：MIT（历史文件声明；原始仓库、版本与授权仍待核验）；收录版本：待核验。

本仓贡献：
- 独立重写中文诊断入口、检查清单与安全案例，覆盖 PnP、工作区、容器边界、真实端口和变量来源。
- 本仓实现只读键状态工具与真实 CLI 回归，新增预算化行为评估；新 MIT 仅覆盖本轮原创文件。

当前正文和工具为本仓独立重写，历史署名及未核验来源事实保留在 skills/env-doctor/NOTICE.txt 与 SOURCE-NOTES.md；本轮原创声明不代替历史来源核验或授权。

## project-verification

[project-verification](skills/project-verification/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创的项目验证资产生成流程：宿主能力探测、launch/doctor/drive/evidence 四段结构、功能清单与生成后自跑一次；与 webapp-testing、env-doctor、agent-evals 的分工单独写明。

生成物落在目标项目的 .verify/<app>/，不进本仓；本仓只保留生成方法。

## systematic-debugging

[systematic-debugging](skills/systematic-debugging/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

本仓贡献：
- 调整诊断日志和配置检查的安全边界，维护本地根因追踪、条件等待与调试参考。
- 诊断示例只输出变量名或 SET/UNSET，禁止在日志和报告中打印环境值。

## test-driven-development

[test-driven-development](skills/test-driven-development/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/test-driven-development)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

本仓贡献：
- 把无条件的“未先写测试就删除代码”改为风险分级的测试先行流程，保留用户已有成果。
- 增加 test-after 证据要求、事故止血、旧代码 characterization、文档/配置替代验证和停止条件。
- 校准 writing-good-tests，保留行为断言、独立期望值和变异检查。

基于 obra MIT 上游的原创改进；保留上游署名，新增规则与示例按本仓 MIT 贡献。

## verification-before-completion

[verification-before-completion](archive/skills/verification-before-completion/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

归档原流程，验证证据规则已整理进交付技能。

## requesting-code-review

[requesting-code-review](archive/skills/requesting-code-review/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/requesting-code-review)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

## receiving-code-review

[receiving-code-review](archive/skills/receiving-code-review/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

## using-git-worktrees

[using-git-worktrees](skills/using-git-worktrees/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

本仓贡献：
- 补充宿主管理工作区、detached HEAD 与 submodule 判别，避免重复创建和误清理。

## finishing-a-development-branch

[finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Sentry](https://github.com/getsentry/skills/tree/0c464f411bdfb8d4c12314b36264d06cb2f60270/skills/pr-writer)；许可：Apache-2.0（仅 references/pr-and-commit.md）；收录版本：0c464f411bdfb8d4c12314b36264d06cb2f60270。
- 来源：[Sentry](https://github.com/getsentry/skills/tree/0c464f411bdfb8d4c12314b36264d06cb2f60270/skills/commit)；许可：Apache-2.0（仅 references/pr-and-commit.md）；收录版本：0c464f411bdfb8d4c12314b36264d06cb2f60270。

本仓贡献：
- 2026-11-03 并入 Sentry commit 与 pr-writer：新增提交信息与 PR 描述参考，改为仓库已有约定优先。
- 整合验证证据契约与成果保护，区分命名分支、detached HEAD 和外部管理工作区。
- 改为复用同状态有效证据、只补失效检查；worktree 归属改用宿主记录或明确创建记录；增加 submodule guard、未提交成果检查和清理授权边界。

## ui-ux-pro-max

[ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Next Level Builder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)；许可：MIT；固定版本：`a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5`。详情：[skills/ui-ux-pro-max/UPSTREAM.json](skills/ui-ux-pro-max/UPSTREAM.json)。
- 来源：[Next Level Builder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5/src/ui-ux-pro-max)；许可：MIT（上游已核验）；收录版本：a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5。

本仓贡献：
- 维护本地检索数据、原生桌面技术栈、来源记录、数据契约及回归测试。
- 移除硬编码宿主用户目录，改为技能根目录调用，并补充与实现/审查技能的职责边界。
- 补回并本地化字体、图标、快照与相关性门禁维护工具；增加离线夹具、原子发布、人工审批与跨平台换行归一化。

目录整体按 MIT 上游派生并保留 LICENSE.txt、NOTICE.txt 与 UPSTREAM.json；本地改写与测试继续按本仓 MIT 提供，不冒充上游原样分发。

## brand

[brand](skills/brand/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验；收录版本：待核验。

本仓贡献：
- 维护品牌模板到设计 token 的同步回归测试，补充项目资源与脚本路径边界。

作者组织已知，精确技能仓库、收录版本和许可仍待核验；同名市场副本不视为原始作者证据。

## design-system

[design-system](skills/design-system/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验（原文件声明 MIT，尚未证实再分发授权）；收录版本：待核验。

本仓贡献：
- 维护分层 token、组件规范、幻灯片数据与生成校验工具，增加相关回归测试。
- 接收 design 迁出的幻灯片参考资料，形成演示文稿的单一维护来源。

精确上游技能仓库仍待核验，不把市场同名条目当作同一版本。

## ui-styling

[ui-styling](skills/ui-styling/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验（原文件声明 MIT，尚未证实再分发授权）；收录版本：待核验。

本仓贡献：
- 维护组件添加、Tailwind 配置生成与脚本回归测试，补充技能根目录调用边界。
- 移除 canvas/poster 职责和重复参考，收窄为 React 项目中的 shadcn/Tailwind 实现层。

许可冲突：SKILL.md 声明 MIT，但本目录 LICENSE.txt 是 Apache-2.0；尚未确认两者各自适用范围。Claudekit 原产品为付费分发，公开 CLI 的许可证不等于技能内容授权，精确来源和收录版本待核验。

## design

[design](skills/design/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验（原文件声明 MIT，尚未证实再分发授权）；收录版本：待核验。

本仓贡献：
- 维护视觉资产路由、Logo/CIP 检索数据及本地生成工具，补充资源依赖说明。
- 将 slides 参考资料迁入 design-system，收窄触发边界并移除固定宿主路径和命令依赖。

精确上游技能仓库与收录版本待核验；聚合市场副本不是原创证明。

## canvas-design

[canvas-design](skills/canvas-design/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Anthropic](https://github.com/anthropics/skills/tree/main/skills/canvas-design)；许可：Apache-2.0（目录 LICENSE.txt；精确收录版本待核验）；收录版本：待核验。

本仓贡献：
- 重构为 brief-first 流程，取消虚构用户审美评价、强制抽象/少字、固定 4–6 段宣言和固定输出格式。
- 新增标准库 TTF/OTF/TTC 字形覆盖检查器、6 项回归测试、渲染后验收清单和字体选择参考。
- 保留本地字体与许可索引；中文字形覆盖改为可执行验证，不能验证时明确报告未验证。

整体按 Apache-2.0 上游派生并保留 LICENSE.txt；字体资产另按 canvas-fonts 中各自许可适用。

## graphify

[graphify](skills/graphify/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Graphify Labs / Safi Shamsi](https://github.com/Graphify-Labs/graphify)；许可：MIT（上游为 Apache-2.0 OR MIT；本派生包选择 MIT）；固定版本：`67f99bd0059dd1bac9e44382907ef9f10098b39f`。详情：[skills/graphify/UPSTREAM.json](skills/graphify/UPSTREAM.json)。
- 来源：[Graphify Labs / Safi Shamsi](https://github.com/Graphify-Labs/graphify/tree/v0.9.56)；许可：Apache-2.0 OR MIT（上游双许可；本派生包选择 MIT）；收录版本：67f99bd0059dd1bac9e44382907ef9f10098b39f。

本仓贡献：
- 收敛触发边界和 fast path，要求先检查图与源文件的新鲜度，小查找回退原生搜索。
- 移除固定子代理工具 schema，改为当前宿主适配、受限内联回退或明确报告能力缺失。
- 把失败/截断/非法 chunk 记录为覆盖缺口；宿主不提供 usage 时成本标为未知。

基于上游 v0.9.56 的本地改进；保留双许可选择说明，派生包选择 MIT。原 safishamsi/graphify 已转为 Graphify-Labs/graphify。

## reverse-skill

[reverse-skill](skills/reverse-skill/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。
- 外部依赖（非技能文本来源）：[haxsd](https://github.com/haxsd/reverse-skills)；许可：MIT（技能包本体；独立仓）。
- 外部依赖（非技能文本来源）：[zhaoxuya520](https://github.com/zhaoxuya520/reverse-skill)；许可：MIT（改写参考，非安装目标；v1.0.1）。

本仓贡献：
- 本仓编写安全研究技能包的路由入口、定位与预检规则；不打包技能包本体。
- 新增跨平台只读预检脚本与离线回归测试，统一检查规则、路由、建案、复核和可选工具资源。
- 安装目标指向 haxsd/reverse-skills（同 toolkit-map 外挂）；zhaoxuya520 仅作改写参考。

原创声明仅覆盖本仓路由文本。技能包本体在 haxsd/reverse-skills；上游第三方仓不作安装目标。

## reverse-skills

reverse-skills · 外部 · **本仓原创**

原创贡献者：haxsd / reverse-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/reverse-skills](https://github.com/haxsd/reverse-skills)。

本仓贡献：
- 独立仓维护精简逆向方法论（路由/授权/分诊/Android）；本仓只登记外部入口。

原创作品在独立仓库维护；本仓只登记为 link=false 的只读依赖（由 reverse-skill 读取），不复制技能内容、不挂进技能目录。上游改编说明见该仓 ATTRIBUTION.md / NOTICE。

## writing-skills

[writing-skills](skills/writing-skills/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Anthropic, PBC.](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`dbd4588f9e1033efb41dad4bef2f7947c8993d44`。详情：[skills/writing-skills/UPSTREAM.json](skills/writing-skills/UPSTREAM.json)。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/writing-skills)；许可：MIT（历史来源；原收录版本待核验）；收录版本：待核验。
- 来源：[Functional Software, Inc. dba Sentry](https://github.com/getsentry/skills/tree/d18b7aa8ba878354e5c348310230e652f7690f9c/skills/skill-writer)；许可：Apache-2.0（本轮方法参考）；收录版本：d18b7aa8ba878354e5c348310230e652f7690f9c。

本仓贡献：
- 重写为改动风险分级、旧新公平对照、触发与执行分离、冻结留出题及质量/安全/成本评估，取消无条件昂贵评估规则。
- 新增可重复案例和评估参考；修正旧格式与授权约束，按文件保留 Anthropic/Sentry Apache-2.0 和历史 obra MIT 许可。

固定 Anthropic skill-creator 与 Sentry skill-writer 只作方法参考，未搬运或执行自动模型脚本；未改写旧资源维持历史许可，原始收录版本不冒充当前上游版本。

## using-superpowers

[using-superpowers](archive/skills/using-superpowers/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/using-superpowers)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

归档保留上游技能发现与宿主适配资料。

## token-efficient-workflow

[token-efficient-workflow](skills/token-efficient-workflow/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓维护共用上下文效率规则与 Codex 入口，明确可选项目辅助脚本和持续性状态更新条件。

## suggesting-rules

[suggesting-rules](skills/suggesting-rules/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Sentry](https://github.com/getsentry/skills/tree/0c464f411bdfb8d4c12314b36264d06cb2f60270/skills/agents-md)；许可：Apache-2.0（仅 references/agents-md.md）；收录版本：0c464f411bdfb8d4c12314b36264d06cb2f60270。

本仓贡献：
- 本仓编写重复偏好沉淀流程，按宿主选择规则落点，先检查既有规则避免重复。
- 2026-11-03 并入 Sentry agents-md：新增整份指令文件的写法参考，加入多宿主单一来源、Windows 符号链接限制与写后核对。

SKILL.md 正文为本仓原创；Apache-2.0 只覆盖 references/agents-md.md。

## ask-questions-if-underspecified

[ask-questions-if-underspecified](archive/skills/ask-questions-if-underspecified/SKILL.md) · 归档 · **第三方引入**

- 来源：[Trail of Bits](https://github.com/trailofbits/skills)；许可：待核验；收录版本：待核验。

保留原组织标识；确切收录提交与对应许可待核验。

## best-of-n-solving

[best-of-n-solving](archive/skills/best-of-n-solving/SKILL.md) · 归档 · **待核验**

- 来源：[原作者待核验；历史归档指向 superpowers 系方法](https://github.com/obra/superpowers)；许可：此具体技能许可待核验；收录版本：待核验。

同上游体系相关不等于已确认由该作者编写；保留来源线索，不宣称原创或已授权。

## dispatching-parallel-agents

[dispatching-parallel-agents](archive/skills/dispatching-parallel-agents/SKILL.md) · 归档 · **第三方引入**

- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/dispatching-parallel-agents)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。

## slides

[slides](archive/skills/slides/SKILL.md) · 归档 · **第三方引入**

- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验；收录版本：待核验。

归档 HTML slides 技能；精确上游技能仓库、收录版本与许可待核验。

## banner-design

[banner-design](archive/skills/banner-design/SKILL.md) · 归档 · **第三方引入**

- 来源：[Claudekit（原文件署名）](https://github.com/claudekit)；许可：待核验（原文件声明 MIT，尚未证实再分发授权）；收录版本：待核验。

精确上游技能仓库与收录版本待核验。

## toolkit-map

toolkit-map · 外部 · **本仓原创**

原创贡献者：haxsd / toolkit-map contributors。
- 原创维护仓库：[https://github.com/haxsd/toolkit-map](https://github.com/haxsd/toolkit-map)。

本仓贡献：
- 独立维护的本机工具发现、验证和选择层。

原创作品在独立仓库维护；本仓只登记外部入口和安装目标，不复制技能内容，许可以原仓库为准。

## webapp-testing

[webapp-testing](skills/webapp-testing/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[anthropics/skills](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4`。详情：[skills/webapp-testing/UPSTREAM.json](skills/webapp-testing/UPSTREAM.json)。

本仓贡献：
- 将固定等待建议调整为可观察界面状态等待，补充宿主浏览器映射、相对路径和进程清理限制。

## mcp-builder

[mcp-builder](skills/mcp-builder/SKILL.md) · 启用 · **第三方引入**

- 上游：[anthropics/skills](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4`。详情：[skills/mcp-builder/UPSTREAM.json](skills/mcp-builder/UPSTREAM.json)。

本地仅补充宿主工具映射、路径与可选付费评估边界，主体保持上游归属。

## supabase-postgres-best-practices

[supabase-postgres-best-practices](skills/supabase-postgres-best-practices/SKILL.md) · 启用 · **第三方引入**

- 上游：[supabase/agent-skills](https://github.com/supabase/agent-skills)；许可：MIT；固定版本：`544bfc56c89afe2b87b20017a59b2c6e9502a1fb`。详情：[skills/supabase-postgres-best-practices/UPSTREAM.json](skills/supabase-postgres-best-practices/UPSTREAM.json)。

保留上游数据库规则；本地主要补充发现入口，不宣称主体原创。

## property-based-testing

[property-based-testing](skills/property-based-testing/SKILL.md) · 启用 · **第三方引入**

- 上游：[trailofbits/skills](https://github.com/trailofbits/skills)；许可：CC-BY-SA-4.0；固定版本：`82fe8226252622fa807643bdca1710901198553a`。详情：[skills/property-based-testing/UPSTREAM.json](skills/property-based-testing/UPSTREAM.json)。

原许可 CC-BY-SA-4.0 继续适用。

## development-workflow

[development-workflow](archive/skills/development-workflow/SKILL.md) · 归档 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓编写精简开发工作流，按范围组织计划、实施、验证与交付，调用既有专项技能而非复制其主体。

## code-review

[code-review](skills/code-review/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Sentry / Functional Software, Inc.](https://github.com/getsentry/skills)；许可：Apache-2.0；固定版本：`d18b7aa8ba878354e5c348310230e652f7690f9c`。详情：[skills/code-review/UPSTREAM.json](skills/code-review/UPSTREAM.json)。
  - 另借鉴：[https://github.com/trailofbits/skills](https://github.com/trailofbits/skills)；版本：`8e54050ae63c2f62224c35b1616efe71865b4777`；范围：differential-review 的 CC-BY-SA-4.0 派生文件 references/differential-review.md（中文改写、只读化、按本仓校准裁剪）；署名与相同方式共享要求见 LICENSE.txt。
  - 另借鉴：[https://github.com/openai/skills](https://github.com/openai/skills)；版本：`49f948faa9258a0c61caceaf225e179651397431`；范围：gh-address-comments 的 scripts/fetch_comments.py（Apache-2.0）改写为 scripts/fetch_pr_comments.py：--pr/--repo/--unresolved、base 仓库解析、分页去重、UTF-8；上游 SKILL.md 的“编号列出、按用户选择处理”并入处理反馈第 0 步。。
  - 另借鉴：[https://github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)；版本：`ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`；范围：references/lean-review.md：中文改写，只取负载假设、精简分类、无具体情形不报与面向非作者的编号四段输出；正确性与安全检查仍走 SKILL.md 主流程。。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/requesting-code-review)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Jesse Vincent / obra](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review)；许可：MIT（上游已核验；收录版本待核验）；收录版本：待核验。
- 来源：[Trail of Bits](https://github.com/trailofbits/skills/tree/8e54050ae63c2f62224c35b1616efe71865b4777/plugins/differential-review/skills/differential-review)；许可：CC-BY-SA-4.0（仅独立差异审查参考）；收录版本：8e54050ae63c2f62224c35b1616efe71865b4777。
- 来源：[OpenAI](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments)；许可：Apache-2.0（仅 scripts/fetch_pr_comments.py）；收录版本：49f948faa9258a0c61caceaf225e179651397431。
- 来源：[DietrichGebert](https://github.com/DietrichGebert/ponytail/tree/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail-review)；许可：MIT（仅 references/lean-review.md）；收录版本：ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10。

本仓贡献：
- 保留只读审查与反馈入口，按差异语义选择差异影响、凭据序列化和 GitHub Actions 专项参考，不把小改动扩大为全仓审计。
- 补充实际权限、数据流与有效防护证据，分开严重程度、置信度和待确认项，新增正反例评估。
- 2026-11-03 并入 gh-address-comments：改写 PR 评论拉取脚本（--pr/--repo/--unresolved、base 仓库解析、分页去重、UTF-8），处理反馈增加拉全与编号步骤。
- 2026-11-30 并入 ponytail-review 的精简审查角度：新增 references/lean-review.md（负载假设、精简分类、无具体情形不报、编号四段输出），不另设审查入口。

通用入口、历史 obra MIT 模板、Sentry Apache-2.0 参考与 Trail of Bits CC-BY-SA-4.0 参考按文件界定许可；原创改进不把整个目录重授单一许可。

## deepseek-subagents

[deepseek-subagents](skills/deepseek-subagents/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓编写 Codex CLI 执行型 DeepSeek 子代理调度、清单校验、进程控制与测试。

## web-design-guidelines

[web-design-guidelines](skills/web-design-guidelines/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines)；许可：待核验（当前仓库无独立许可文件）；收录版本：本地元数据 1.0.0；对应提交待核验。
- 来源：[Vercel](https://github.com/vercel-labs/web-interface-guidelines)；许可：远程规范许可待核验；收录版本：待核验。

本仓贡献：
- 重新编写审查范围、证据、输出和失败边界；未复制远程规则集。
- 联网失败时禁止伪造合规结论，并把源码审查与浏览器行为验证分开。

技能文本来源于 Vercel agent-skills；远程规范另有来源，二者分别核验，历史再分发许可仍待确认。

## podcast-to-article

[podcast-to-article](skills/podcast-to-article/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[冯雷 (MarsWave)](https://github.com/orange2ai/podcast-to-article)；许可：MIT；固定版本：`efc43919962e8356058057c4b5fd32c57876e6b7`。详情：[skills/podcast-to-article/UPSTREAM.json](skills/podcast-to-article/UPSTREAM.json)。

本仓贡献：
- 增加 Windows UTF-8 兼容、本地协作说明和脚本调用适配，精简不参与工作流的资源。

## work-humanizer

[work-humanizer](skills/work-humanizer/SKILL.md) · 启用 · **第三方引入**

- 上游：[Pawel Huryn](https://github.com/phuryn/work-humanizer)；许可：MIT；固定版本：`0a9065791d021f3dda695f3887cb2ae4c0eacbcf`。详情：[skills/work-humanizer/UPSTREAM.json](skills/work-humanizer/UPSTREAM.json)。
  - 另借鉴：[https://github.com/MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua)；版本：`d09d9091d28b9b8ea77a1f399fb857061a368784`；范围：references/zh.md：中文「说人话」编辑规则（范围、保真、只做哪些改动、写平实授权、缺来源处理、交付前核对）与改写例子，中文精简改写；许可全文见 LICENSES/MIT-MrGeDiao-shuorenhua.txt。

本仓贡献：
- 2026-12-03 新增 references/zh.md：并入 MrGeDiao/shuorenhua（MIT）的中文说人话规则，按原地最小改动处理中文。

原文主体来自 Pawel Huryn；本地 slim 打包、中文触发和 Windows 编码修正不宣称整项原创。

## excalidraw-diagrams

[excalidraw-diagrams](skills/excalidraw-diagrams/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 外部依赖（非技能文本来源）：[excalidraw/cli](https://github.com/excalidraw/cli)；许可：MIT；固定版本：`55fe7f494837078781a062c4d3faf29c159ebec5`。详情：[skills/excalidraw-diagrams/UPSTREAM.json](skills/excalidraw-diagrams/UPSTREAM.json)。
- 来源：[Cathryn Lavery](https://github.com/cathrynlavery/diagram-design/tree/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6/skills/diagram-design)；许可：MIT（上游已核验）；收录版本：8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6。

本仓贡献：
- 本仓编写本地渲染 wrapper 技能文本和最小示例，使用官方 CLI 而不复制 CLI 源码。
- 2026-12-03 新增「先想清楚画什么」：借鉴 diagram-design 的删减原则、复杂度上限、强调色焦点和先定语义再选图型，改写为 Excalidraw 适用的图型表。

渲染 wrapper 部分为本仓原创；「先想清楚画什么」一节借鉴 diagram-design（MIT）。UPSTREAM.json 记录的是 CLI 依赖，不是本技能文本的上游；CLI 的 MIT 许可不自动覆盖本仓文本。

## windows-powershell-safe

[windows-powershell-safe](skills/windows-powershell-safe/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Misaka Mikoto](https://github.com/Misaka-Mikoto-Tech/agent-skills)；许可：MIT；固定版本：`711abaf61e1b8d770d355e05b75e9641afa7b25e`。详情：[skills/windows-powershell-safe/UPSTREAM.json](skills/windows-powershell-safe/UPSTREAM.json)。
  - 另借鉴：[https://github.com/agent-shells/powershell-skills](https://github.com/agent-shells/powershell-skills)；版本：`4f389f0982654b57d04646c19084e40ac7bd2a1a`；范围：Stop rules / failure-retry wording only。
  - 另借鉴：[https://github.com/github/awesome-copilot](https://github.com/github/awesome-copilot)；版本：`e2306b6922220f28d91ef5f7f2eaeb6de99913a0`；范围：references/pester.md：Pester v5/v6 两阶段模型、Mock 与迁移要点，中文改写并在 Pester 6.2.0 上实跑示例。

本仓贡献：
- 中文精简改写，加入安全调用决策顺序、宿主版本边界、失败停止规则和经验参考。
- 2026-11-03 新增 references/pester.md：改编 awesome-copilot pester-migration（MIT），示例在 Pester 6.2.0 上实跑。

## skill-scanner

[skill-scanner](skills/skill-scanner/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Sentry / Functional Software, Inc.](https://github.com/getsentry/skills)；许可：Apache-2.0；固定版本：`d18b7aa8ba878354e5c348310230e652f7690f9c`。详情：[skills/skill-scanner/UPSTREAM.json](skills/skill-scanner/UPSTREAM.json)。

本仓贡献：
- 本仓原创重写标准库只读扫描器、结构化脱敏输出、扫描边界与离线回归测试。
- 基于 Sentry 方法重写中文审查入口，接入 toolkit-map，移除 uv 和特定宿主硬依赖。

原创贡献仅覆盖本仓改写和实现；保留 Sentry 上游署名与 Apache-2.0。静态线索和无命中均不是安全认证。

## skill-discovery

[skill-discovery](skills/skill-discovery/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创的按需技能发现入口：定位收藏仓库、按分类表或关键词检索目录、只加载匹配的 SKILL.md。

只读检索，不复制、不安装；仓库位置按环境变量和常见路径解析，找不到时询问用户。

## variant-analysis

[variant-analysis](skills/variant-analysis/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Trail of Bits](https://github.com/trailofbits/skills)；许可：CC-BY-SA-4.0；固定版本：`8e54050ae63c2f62224c35b1616efe71865b4777`。详情：[skills/variant-analysis/UPSTREAM.json](skills/variant-analysis/UPSTREAM.json)。

本仓贡献：
- 本仓中文改写已知缺陷校准、逐轴泛化、证据分诊与停止条件，加入跨宿主和缺工具回退。
- 新增独立正反例评估场景与报告契约，不绑定 Claude 插件工作流或默认安装 CodeQL/Semgrep。

基于 Trail of Bits 的原创改进；文本与改编参考继续按 CC-BY-SA-4.0 署名、标明修改并相同方式共享。

## waiting-and-async

[waiting-and-async](skills/waiting-and-async/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创：把「用猜测时长等待」这一浪费形状写成可判定规则（前台阻塞/完成通知优先、条件短轮询 2~5 秒、单次 sleep 上限、时间线证据），并给出宿主完成通知的 10 秒探针与等待反例参考。

规则为原创整理；本机实测仅覆盖 DSH 上的完成通知行为，不构成其他宿主的通用结论。

## prompt-optimizer

[prompt-optimizer](skills/prompt-optimizer/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Functional Software, Inc. dba Sentry](https://github.com/getsentry/skills)；许可：Apache-2.0；固定版本：`d12f250460ffd961f549dbebf7eeb0cf4afd4c2e`。详情：[skills/prompt-optimizer/UPSTREAM.json](skills/prompt-optimizer/UPSTREAM.json)。

本仓贡献：
- 独立中文重写可复用 prompt 的契约、候选对照、留出验证和交付证据。
- 新增间接注入、工具授权、秘密占位与非 prompt 瓶颈的停止边界。
- 独立实现标准库 prompt/eval 审计、blocking 回归比较、离线测试和合成验收场景。

方法参考 Sentry 的 Apache-2.0 prompt-optimizer，并审阅 Trail of Bits static-analysis 的质量门；未搬运上游文本、脚本或示例。provider 行为未被本轮验证。

## pdf-toolkit

[pdf-toolkit](skills/pdf-toolkit/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。
- 外部依赖（非技能文本来源）：[pypdf contributors](https://github.com/py-pdf/pypdf)；许可：BSD-3-Clause。
- 外部依赖（非技能文本来源）：[pdfplumber contributors](https://github.com/jsvine/pdfplumber)；许可：MIT。
- 外部依赖（非技能文本来源）：[ReportLab contributors](https://github.com/reportlab/reportlab)；许可：BSD-3-Clause。
- 外部依赖（非技能文本来源）：[Poppler contributors](https://poppler.freedesktop.org/)；许可：GPL-2.0-or-later。

本仓贡献：
- 本仓独立实现 PDF 检查、文本/表格提取、合并/拆分/旋转、加密、表单、创建、水印与页图渲染 CLI。
- 设计路径越界、输出覆盖、密码泄漏和写入后验证边界，并加入标准库单元测试与可选依赖集成测试。

能力需求参考公开 PDF 工作流，但未复制受限技能的文本或代码；这里只登记未打包的外部运行时依赖。

## gh-fix-ci

[gh-fix-ci](skills/gh-fix-ci/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[OpenAI](https://github.com/openai/skills)；许可：Apache-2.0；固定版本：`49f948faa9258a0c61caceaf225e179651397431`。详情：[skills/gh-fix-ci/UPSTREAM.json](skills/gh-fix-ci/UPSTREAM.json)。

本仓贡献：
- 中文重写流程与根因分类表；脚本新增 --branch/--run、按 job 的 --log-failed、UTF-8 解码与片段窗口调整，并补离线单元测试。

基于 OpenAI gh-fix-ci（Apache-2.0）的原创改进；保留上游版权与许可。

## codebase-architecture

[codebase-architecture](skills/codebase-architecture/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Matt Pocock](https://github.com/mattpocock/skills)；许可：MIT；固定版本：`4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`。详情：[skills/codebase-architecture/UPSTREAM.json](skills/codebase-architecture/UPSTREAM.json)。

本仓贡献：
- 合并 improve-codebase-architecture 与 codebase-design 为中文入口和单份参考；新增瘦身场景能力账本，路由到本仓技能。

基于 Matt Pocock skills（MIT）的原创改进。

## session-handoff

[session-handoff](skills/session-handoff/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Matt Pocock](https://github.com/mattpocock/skills)；许可：MIT；固定版本：`4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`。详情：[skills/session-handoff/UPSTREAM.json](skills/session-handoff/UPSTREAM.json)。

本仓贡献：
- 新增写前核实、结构模板、决定与否决理由、用户规则、存放位置边界与自检。

基于 Matt Pocock handoff（MIT）的原创改进。

## source-research

[source-research](skills/source-research/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Matt Pocock](https://github.com/mattpocock/skills)；许可：MIT；固定版本：`4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`。详情：[skills/source-research/UPSTREAM.json](skills/source-research/UPSTREAM.json)。
- 来源：[Hugging Face](https://github.com/huggingface/skills/tree/25910b3d0ba31a2ba102f901cdc9e008c278a69c/skills/huggingface-papers)；许可：Apache-2.0（仅 references/papers.md）；收录版本：25910b3d0ba31a2ba102f901cdc9e008c278a69c。
- 来源：[GitHub](https://github.com/github/awesome-copilot/tree/e2306b6922220f28d91ef5f7f2eaeb6de99913a0/skills/doublecheck)；许可：MIT（仅 references/claim-check.md）；收录版本：e2306b6922220f28d91ef5f7f2eaeb6de99913a0。

本仓贡献：
- 新增来源分级、版本日期记录、冲突与待核实写法、实测验证、网页内容不当指令和笔记模板。
- 2026-11-03 新增论文查询参考（改编 huggingface-papers）与成稿复核参考（参考 doublecheck）。

基于 Matt Pocock research（MIT）的原创改进；参考文件按文件界定许可。

## threat-model

[threat-model](skills/threat-model/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[OpenAI](https://github.com/openai/skills)；许可：Apache-2.0；固定版本：`49f948faa9258a0c61caceaf225e179651397431`。详情：[skills/threat-model/UPSTREAM.json](skills/threat-model/UPSTREAM.json)。

本仓贡献：
- 中文重写并精简威胁建模流程与输出契约；新增 LLM/agent 应用专项参考与存放位置边界。

基于 OpenAI security-threat-model（Apache-2.0）的原创改进。

## agent-evals

[agent-evals](skills/agent-evals/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[LangChain](https://github.com/langchain-ai/langchain-skills/tree/126c384d8552dcb476b226c244172186cc3f4328/config/skills/eval-engineering)；许可：MIT（仅思路参考，未复制原文）；收录版本：待核验。
- 来源：[GitHub](https://github.com/github/awesome-copilot/tree/e2306b6922220f28d91ef5f7f2eaeb6de99913a0/skills/eval-driven-dev)；许可：MIT（仅思路参考，未复制原文）；收录版本：e2306b6922220f28d91ef5f7f2eaeb6de99913a0。
- 来源：[Seth Hobson](https://github.com/wshobson/agents/tree/7e2fb559cf4b824b27f1fec49fe88f7511066d26/plugins/llm-finetuning/skills/eval-harness-first)；许可：MIT（仅思路参考，未复制原文）；收录版本：待核验。
- 来源：[Denis Shiryaev](https://github.com/DenisSergeevitch/agents-best-practices/tree/da245f8cbfc4c358e8c3cde61dbb703bd40292bc/references/evals.md)；许可：MIT（上游已核验；harness-evals.md 为中文精简改编）；收录版本：da245f8cbfc4c358e8c3cde61dbb703bd40292bc。

本仓贡献：
- 本仓独立编写评估流程：错误分析先于指标、确定性评分优先、评审校准、多次试验与置信区间、基线对比与 CI 门禁。
- 新增标准库脚本 eval_report.py（汇总、对比、评审校准）与离线单元测试。
- 2026-12-03 新增 references/harness-evals.md：Agent 运行框架评估（用例重放、轨迹评分、脚手架消融、回归闭环、上线门槛）。

## python-uv-workflow

[python-uv-workflow](skills/python-uv-workflow/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 来源：[Trail of Bits](https://github.com/trailofbits/skills/tree/711af095215ad4ecde5b90cd1d0124b3f1c4ca9e/plugins/modern-python/skills/modern-python)；许可：CC-BY-SA-4.0（仅思路参考，未复制原文）；收录版本：711af095215ad4ecde5b90cd1d0124b3f1c4ca9e。
- 来源：[Seth Hobson](https://github.com/wshobson/agents/tree/7e2fb559cf4b824b27f1fec49fe88f7511066d26/plugins/python-development/skills/uv-package-manager)；许可：MIT（仅思路参考，未复制原文）；收录版本：待核验。

本仓贡献：
- 本仓独立编写：已有工具链优先、PEP 723 脚本、依赖组与锁文件、CI 用 --locked、ty 仍为 Beta 时不替换现有检查器、Windows 路径与编码注意和分步迁移。

## xlsx

[xlsx](skills/xlsx/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Anthropic, PBC.](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`2c5958ecac7cee2b583967a2c4981d0f4a75c579`。详情：[skills/xlsx/UPSTREAM.json](skills/xlsx/UPSTREAM.json)。
- 来源：[Anthropic, PBC.](https://github.com/anthropics/skills/tree/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/xlsx)；许可：Apache-2.0（上游已核验）；收录版本：2c5958ecac7cee2b583967a2c4981d0f4a75c579。

本仓贡献：
- 中文入口、触发边界，以及 Windows / toolkit-map / 依赖说明；不假设上游环境已预装。
- 与另外两份 Office 技能抽出共用 OOXML schema，并改校验脚本路径解析。
- soffice 增加 Windows 可执行文件查找；xlsx 的公式重算找不到 LibreOffice 时停止并报告。

基于 Anthropic Office 技能（Apache-2.0）的原创改进；schema 只保留一份在 shared/office/schemas/。pptx 与 design-system 的 HTML 幻灯片及归档 slides 切开，未解档 slides。

## docx

[docx](skills/docx/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Anthropic, PBC.](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`2c5958ecac7cee2b583967a2c4981d0f4a75c579`。详情：[skills/docx/UPSTREAM.json](skills/docx/UPSTREAM.json)。
- 来源：[Anthropic, PBC.](https://github.com/anthropics/skills/tree/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/docx)；许可：Apache-2.0（上游已核验）；收录版本：2c5958ecac7cee2b583967a2c4981d0f4a75c579。

本仓贡献：
- 中文入口、触发边界，以及 Windows / toolkit-map / 依赖说明；不假设上游环境已预装。
- 与另外两份 Office 技能抽出共用 OOXML schema，并改校验脚本路径解析。
- soffice 增加 Windows 可执行文件查找；xlsx 的公式重算找不到 LibreOffice 时停止并报告。

基于 Anthropic Office 技能（Apache-2.0）的原创改进；schema 只保留一份在 shared/office/schemas/。pptx 与 design-system 的 HTML 幻灯片及归档 slides 切开，未解档 slides。

## pptx

[pptx](skills/pptx/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Anthropic, PBC.](https://github.com/anthropics/skills)；许可：Apache-2.0；固定版本：`2c5958ecac7cee2b583967a2c4981d0f4a75c579`。详情：[skills/pptx/UPSTREAM.json](skills/pptx/UPSTREAM.json)。
- 来源：[Anthropic, PBC.](https://github.com/anthropics/skills/tree/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/pptx)；许可：Apache-2.0（上游已核验）；收录版本：2c5958ecac7cee2b583967a2c4981d0f4a75c579。

本仓贡献：
- 中文入口、触发边界，以及 Windows / toolkit-map / 依赖说明；不假设上游环境已预装。
- 与另外两份 Office 技能抽出共用 OOXML schema，并改校验脚本路径解析。
- soffice 增加 Windows 可执行文件查找；xlsx 的公式重算找不到 LibreOffice 时停止并报告。

基于 Anthropic Office 技能（Apache-2.0）的原创改进；schema 只保留一份在 shared/office/schemas/。pptx 与 design-system 的 HTML 幻灯片及归档 slides 切开，未解档 slides。

## documentation-and-adrs

[documentation-and-adrs](skills/documentation-and-adrs/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Addy Osmani](https://github.com/addyosmani/agent-skills)；许可：MIT；固定版本：`8e6726dc1deab6637dc6c1a7610673bb7024a18c`。详情：[skills/documentation-and-adrs/UPSTREAM.json](skills/documentation-and-adrs/UPSTREAM.json)。
- 来源：[Addy Osmani](https://github.com/addyosmani/agent-skills/tree/8e6726dc1deab6637dc6c1a7610673bb7024a18c/skills/documentation-and-adrs)；许可：MIT（上游已核验）；收录版本：8e6726dc1deab6637dc6c1a7610673bb7024a18c。

本仓贡献：
- 中文入口与存放位置边界：公开仓库不要把内部审查记录写进禁写路径。

基于 Addy Osmani documentation-and-adrs（MIT）的原创改进。

## performance-optimization

[performance-optimization](skills/performance-optimization/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Addy Osmani](https://github.com/addyosmani/agent-skills)；许可：MIT；固定版本：`ee3e8504246bd2ee1be3f3670555e48c9c62212a`。详情：[skills/performance-optimization/UPSTREAM.json](skills/performance-optimization/UPSTREAM.json)。
- 来源：[Addy Osmani](https://github.com/addyosmani/agent-skills/tree/ee3e8504246bd2ee1be3f3670555e48c9c62212a/skills/performance-optimization)；许可：MIT（上游已核验）；收录版本：ee3e8504246bd2ee1be3f3670555e48c9c62212a。

本仓贡献：
- 中文入口与依赖边界；将上游仓级 performance-checklist.md 纳入本技能并改相对路径。

基于 Addy Osmani performance-optimization（MIT）的原创改进；随附 optimization-patterns.md 与 performance-checklist.md。

## api-and-interface-design

[api-and-interface-design](skills/api-and-interface-design/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Addy Osmani](https://github.com/addyosmani/agent-skills)；许可：MIT；固定版本：`63128d0d4515cc074f304c3a429343c5afeff978`。详情：[skills/api-and-interface-design/UPSTREAM.json](skills/api-and-interface-design/UPSTREAM.json)。
- 来源：[Addy Osmani](https://github.com/addyosmani/agent-skills/tree/63128d0d4515cc074f304c3a429343c5afeff978/skills/api-and-interface-design)；许可：MIT（上游已核验）；收录版本：63128d0d4515cc074f304c3a429343c5afeff978。

本仓贡献：
- 中文入口；示例栈按当前仓库惯例替换，不把示例依赖当成必须安装项。

基于 Addy Osmani api-and-interface-design（MIT）的原创改进。

## ci-cd-and-automation

[ci-cd-and-automation](skills/ci-cd-and-automation/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Addy Osmani](https://github.com/addyosmani/agent-skills)；许可：MIT；固定版本：`a4a21f6390a83e62dc3c69a91e25ad7984a7bbd6`。详情：[skills/ci-cd-and-automation/UPSTREAM.json](skills/ci-cd-and-automation/UPSTREAM.json)。
- 来源：[Addy Osmani](https://github.com/addyosmani/agent-skills/tree/a4a21f6390a83e62dc3c69a91e25ad7984a7bbd6/skills/ci-cd-and-automation)；许可：MIT（上游已核验）；收录版本：a4a21f6390a83e62dc3c69a91e25ad7984a7bbd6。

本仓贡献：
- 中文入口，并与本仓 gh-fix-ci 分工：本技能建设流水线与门禁，已失败运行先走 gh-fix-ci。

基于 Addy Osmani ci-cd-and-automation（MIT）的原创改进。固定版本为拉取时该路径最近一次变更的完整提交，不登记浮动 main。

## code-simplification

[code-simplification](skills/code-simplification/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Addy Osmani](https://github.com/addyosmani/agent-skills)；许可：MIT；固定版本：`f1f6fbf3981076da73455bf3b754f5864208a93d`。详情：[skills/code-simplification/UPSTREAM.json](skills/code-simplification/UPSTREAM.json)。
- 来源：[Addy Osmani](https://github.com/addyosmani/agent-skills/tree/f1f6fbf3981076da73455bf3b754f5864208a93d/skills/code-simplification)；许可：MIT（上游已核验）；收录版本：f1f6fbf3981076da73455bf3b754f5864208a93d。
- 来源：[Anthropic, PBC.](https://github.com/anthropics/claude-plugins-official/tree/aecd4c852f10b466245f18383fa6aad8c0b10d57/plugins/code-simplifier)；许可：Apache-2.0（仅方法启发，未搬运插件文件）；收录版本：aecd4c852f10b466245f18383fa6aad8c0b10d57。

本仓贡献：
- 中文入口，并与 codebase-architecture、code-review 分工；将 CLAUDE.md 映射为宿主中立的项目约定。
- 同时保留 MIT 与启发源 Apache-2.0 署名。

基于 Addy Osmani code-simplification（MIT）的原创改进；启发源为 Anthropic Claude Code Simplifier 插件（Apache-2.0）。该提交没有 scripts/quality。

## security-audit

[security-audit](skills/security-audit/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Cloudflare, Inc.](https://github.com/cloudflare/security-audit-skill)；许可：MIT；固定版本：`c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`。详情：[skills/security-audit/UPSTREAM.json](skills/security-audit/UPSTREAM.json)。
- 来源：[Cloudflare, Inc.](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8/skills/security-audit)；许可：MIT（上游已核验）；收录版本：c1c8a8c1471069fb0e188eeaff69b8e8db6564a8。

本仓贡献：
- 收紧触发词，避免与 code-review、threat-model 抢日常审查。
- 按本仓边界改产物目录，禁止写入或提交公开仓库的内部资料路径。

基于 Cloudflare security-audit（MIT）的原创改进。

## minimal-change

[minimal-change](skills/minimal-change/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[DietrichGebert](https://github.com/DietrichGebert/ponytail)；许可：MIT；固定版本：`ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`。详情：[skills/minimal-change/UPSTREAM.json](skills/minimal-change/UPSTREAM.json)。
- 来源：[DietrichGebert](https://github.com/DietrichGebert/ponytail/tree/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail)；许可：MIT（上游已核验）；收录版本：ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10。

本仓贡献：
- 中文改写为宿主中立的「最小完整改动」流程，并与 code-simplification、code-review、codebase-architecture、test-driven-development 分工。
- 加入瘦身原则（有用功能与修复全留，只砍明显多余的防御代码和凑数测试，拿不准就保留）与收尾风险说明；去掉 Claude Code 专属命令、状态栏、hooks、看板与统计。

基于 DietrichGebert/ponytail 核心技能（MIT）的原创改进；上游 ponytail-review 的精简角度并入 code-review/references/lean-review.md。

## frontend-taste

[frontend-taste](skills/frontend-taste/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Google Gemini](https://github.com/google-gemini/demolab)；许可：Apache-2.0；固定版本：`6a5e364114af46a31afd64f833a41e3d83271da6`。详情：[skills/frontend-taste/UPSTREAM.json](skills/frontend-taste/UPSTREAM.json)。
- 来源：[Google Gemini](https://github.com/google-gemini/demolab/tree/6a5e364114af46a31afd64f833a41e3d83271da6/skills/gemini-frontend-design)；许可：Apache-2.0（上游已核验）；收录版本：6a5e364114af46a31afd64f833a41e3d83271da6。

本仓贡献：
- 中文改写为宿主中立的前端审美流程：保留视觉方向、首屏形式、字体纪律、图像与动效、反套路清单和交付前清单的全部核心规则，去掉只针对 Gemini 模型的说法与宿主专属生图工具名。
- 生图改为可选（没有时用 SVG/CSS 或用户素材）；截图自检落到 webapp-testing 的 Playwright（桌面逐屏 + 390x844 手机，查横向溢出），并与 ui-ux-pro-max、ui-styling、design-system、web-design-guidelines、design、canvas-design 分工。

基于 google-gemini/demolab gemini-frontend-design（Apache-2.0）的原创改进；上游自报的偏好胜率方法未公开，本仓不引用。

## java-spring-boot

[java-spring-boot](skills/java-spring-boot/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[GitHub](https://github.com/github/awesome-copilot)；许可：MIT；固定版本：`248b8a4c2574212218cf6b219c9d8c6eca1eefca`。详情：[skills/java-spring-boot/UPSTREAM.json](skills/java-spring-boot/UPSTREAM.json)。
  - 另借鉴：[https://github.com/github/awesome-copilot](https://github.com/github/awesome-copilot)；版本：`248b8a4c2574212218cf6b219c9d8c6eca1eefca`；范围：测试切片决策表与 references 下 12 份测试参考（原样）。
  - 另借鉴：[https://github.com/github/awesome-copilot](https://github.com/github/awesome-copilot)；版本：`248b8a4c2574212218cf6b219c9d8c6eca1eefca`；范围：风险分级、症状决策表与 references 下 8 份 JDK 诊断参考（原样）。
  - 另借鉴：[https://github.com/Kotlin/kotlin-backend-agent-skills](https://github.com/Kotlin/kotlin-backend-agent-skills)；版本：`fd0ed521d22efd28221d532c9abab97af0b9bf0e`；范围：references/transactions.md 与 references/startup-wiring.md：中文改写为 Java，许可全文见 LICENSES/MIT-Kotlin-kotlin-backend-agent-skills.txt。

本仓贡献：
- 中文主文件合并 java-springboot、spring-boot-testing、java-diagnostics 三个入口：按任务读参考、按切片选测试、诊断按风险分级。
- 用 Java 重写 Kotlin/kotlin-backend-agent-skills 的事务一致性与 Spring 上下文装配推理两篇参考。

## agent-harness-design

[agent-harness-design](skills/agent-harness-design/SKILL.md) · 启用 · **原创改进（基于上游）**

原创贡献者：agent-skills contributors。
- 上游：[Denis Shiryaev](https://github.com/DenisSergeevitch/agents-best-practices)；许可：MIT；固定版本：`da245f8cbfc4c358e8c3cde61dbb703bd40292bc`。详情：[skills/agent-harness-design/UPSTREAM.json](skills/agent-harness-design/UPSTREAM.json)。

本仓贡献：
- SKILL.md 中文精简改写，去掉联网自我更新步骤；只收 11 篇核心参考，评估部分并入 agent-evals。

## docker-and-compose

[docker-and-compose](skills/docker-and-compose/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创 Dockerfile 与 Compose 硬化流程：多阶段最小镜像、非 root、版本钉死、.dockerignore、健康检查与秘密隔离。

只读原则优先；未内置并复制第三方仓库文本。

## database-migrations

[database-migrations](skills/database-migrations/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创零停机数据库迁移方法：Expand-and-Contract、防锁表 DDL、大表分批回填、滚动发布兼容与回滚验证。

跨引擎通用风险框架，不绑定特定 ORM。

## observability-and-logging

[observability-and-logging](skills/observability-and-logging/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创可观测性约定：Trace/Metric/Log 分工、request_id/trace_id 关联、高基数拦截、日志脱敏与 SLI/SLO 告警。

示例概念通用，不依赖特定付费平台。

## release-engineering

[release-engineering](skills/release-engineering/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创发版硬顺序与门禁：实测确认、精确提交 CI 全绿、SemVer 判定、真实 Changelog 与产物卫生。

适用于多平台公开发布与内部服务发版。

## agent-cli-design

[agent-cli-design](skills/agent-cli-design/SKILL.md) · 启用 · **本仓原创**

原创贡献者：agent-skills contributors。
- 原创维护仓库：[https://github.com/haxsd/agent-skills](https://github.com/haxsd/agent-skills)。

本仓贡献：
- 本仓原创面向 Agent 的 CLI 设计契约：--json、stdout/stderr 分离、0/1/2 退出码、只读默认、幂等与跨平台防翻车。

沉淀本仓零依赖工具与安装器的通用实践。
