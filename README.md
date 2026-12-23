# agent-skills

[中文](README.md) · [English](README-EN.md)

> 按用途分类的 agent 技能库：64 个启用技能、12 个归档技能、10 个用途分类，按目录索引查、按需安装。

## 核心能力

- **64 个启用技能**：覆盖十类：需求与规划；实现与代理编排；质量、调试与审查；Git 隔离与交付；品牌、设计与 UI；写作与内容；文档与办公；知识图谱、调研与安全研究；技能维护与运行效率；数据库与后端。全部在 `skills/<name>/` 保持稳定路径。
- **12 个归档技能**：历史技能与草稿放在 `archive/`，默认不安装，可作维护参考。
- **目录索引**：分类、价值判断与升级建议写入 `catalog.json`，人读版本见[分类目录](docs/catalog.md)。
- **来源可溯**：每项技能登记来源（第三方引入 / 原创 / 原创改进 / 待核验）与许可证，见[署名说明](ATTRIBUTION.md)与[逐项来源登记](docs/sources/skill-provenance.json)。
- **可卸载安装**：`install.ps1`（Windows 目录联接）和 `install.sh`（Linux / macOS 符号链接）把技能挂到各 agent 目录，仓库保存内容，卸载只删联接、保留真实目录。

## 安装

仓库是收藏集，不要求全部安装。安装器默认只装核心集，其余交给 `skill-discovery` 按需检索。Windows 用 `install.ps1`，Linux / macOS 用 `install.sh`，参数一一对应：

```powershell
.\install.ps1 -DryRun
.\install.ps1
```

```bash
./install.sh --dry-run
./install.sh
```

核心集（`manifest.json` 的 `presets.core`）包含需求分流、最小改动、调试、测试、计划、审查与交付等常驻流程，以及 `skill-discovery`。它在任务超出常驻能力时检索本仓目录，只加载匹配的 `SKILL.md`，不复制、不安装。单个技能按需加装，全量安装要显式指定：

```powershell
.\install.ps1 -Only pdf-toolkit
.\install.ps1 -Preset all
```

完整安装、卸载与外部源配置见[安装指南](docs/guides/installation.md)。[DeepSeek API 助手](skills/deepseek-subagent-orchestration/SKILL.md)保留当前 GPT 主代理，在用户明确要求 DeepSeek 委派时把独立工作块交给自己的 `deepseek-flash` API；需要 Codex CLI 进程和完整本机工具链时改用 `deepseek-subagents`，两条路线互斥。

## 仓库结构

```text
skills/    启用的技能，按名称保留稳定路径
archive/   历史技能、规则与草稿，默认不安装
shared/    共用资源
docs/      分类索引、安装维护指南与来源登记
scripts/   仓库检查与生成工具
tests/     离线回归测试
```

`catalog.json` 保存人工判断，`manifest.json` 管理安装目标，`external.json` 登记独立维护的 [toolkit-map](https://github.com/haxsd/toolkit-map)（挂进技能目录）与 [reverse-skills](https://github.com/haxsd/reverse-skills)（不挂链接，clone 到 `~/tools/reverse-skills` 后由 `reverse-skill` 入口读取）。

## 维护

新增或清理技能时先查[分类目录](docs/catalog.md)，按[维护指南](docs/guides/maintenance.md)更新索引并跑仓库检查。第三方技能需固定上游版本、保留许可证；原创改进保留上游作者与许可。

## 文档

- [分类目录](docs/catalog.md)
- [设计类选型指南](docs/guides/design-routing.md)
- [三仓生态与规则分层](docs/guides/ecosystem.md)
- [安装指南](docs/guides/installation.md)
- [维护指南](docs/guides/maintenance.md)
- [文档导航](docs/README.md)

## 许可证

本仓库自身内容以 [MIT](LICENSE) 提供；各技能随附的第三方材料仍按其自身许可，见 [NOTICE](NOTICE)。
