# 维护与检查

新增或更新技能时，在 `docs/sources/skill-provenance.json` 登记每项的创作归属：

- `upstream`：第三方引入，标作者和原始来源，保留许可证。
- `original`：本仓独立编写，写清原创贡献；外部工具依赖单独列出，不冒充技能文本上游。
- `derived`：原创改进（基于上游），同时写上游来源与本仓贡献，保留原作者和许可。
- `unverified`：来源证据不足，保留已知线索与待核验项，不默认算原创或已获再分发授权。

已有固定版本继续由 `upstreamFiles` 引用各项 `UPSTREAM.json`；原创 wrapper 的工具来源用 `dependencyFiles`。
历史来源未找回确切提交时用 `sources` 标注作者、URL、已知许可和待核验版本，不能拿当前上游 HEAD 充当原收录版本。
格式、路径、安装或编码适配本身不意味着整项原创；原创改进声明仅覆盖本仓新增部分。

`ATTRIBUTION.md`、`docs/catalog.md` 和每项 `SKILL.md` 的来源提示由 audit 从登记自动生成，不要手动改这些区块。
`--check` 会检查来源覆盖、非法重标原创、越界来源路径和生成内容漂移。新增技能必须先登记来源。

同时更新 `catalog.json` 的分类、价值、问题和验收场景；在 `manifest.json` 只维护名字、原始目录归属和安装目标。
`manifest.origin` 是安装来源目录，不是作者或著作权归属。不要把实时描述、文件数和字节数再手工缓存一份。

## 新增前的检查

引入第三方技能时先用 [skill-scanner](../../skills/skill-scanner/SKILL.md) 做只读风险检查，再人工复核提示指令、脚本、权限和覆盖缺口。
扫描不运行目标，不安装其依赖；无命中不代表安全，超限、内部链接或不可读内容须如实保留。
扫描器与本页的一致性 audit 分工不同，前者检查可疑行为，后者检查登记与文档。

新增还是升级按触发条件、输入和产出判断：职责独立才建新入口；增强既有任务时优先在原路径新增按需参考。
例如 skill-scanner（技能引入检查）与 variant-analysis（已知缺陷同族排查）独立启用；技能写作、通用审查和环境诊断的增强留在原有入口。

## 技能行为评估与许可边界

修改行为规则前先定义任务、证据和预算，用旧版或无技能作对照；把触发正确性与实际产出质量分开。
重大行为改动用独立上下文案例和未参与调优的留出题，引用、路径或格式修正做相应机械检查。
基线已经满足目标时不强造失败；无法观察 tokens、耗时或真实运行状态时写未知。

各包的 `EVAL.md` 与 `evals/cases.json` 只保存可重复的方法和合成案例；本机结果、对话和审查记录写私有记录仓库。
只读小工具的 CLI 回归与模型行为评估是两类证据，不能互相代替，也不自动授权付费模型调用或安装工具。

混合来源的许可按文件范围保留：通用入口与独立专项参考分别注明，CC-BY-SA 参考保持同许可，Apache 材料保留完整许可和版权。
本仓新增版权说明不证明历史未核验来源已获授权；独立重写与历史署名同时记录。

## 运行仓库检查

用工具地图已经验证的 Python 与 Node 绝对路径运行：

```powershell
$python = '<Python 的已验证绝对路径>'
& $python scripts/audit_skills.py --write
& $python scripts/audit_skills.py --check
& $python scripts/check_docs.py
& $python -m unittest discover -s tests -q
& $python skills/ui-ux-pro-max/scripts/validate_data.py
& $python skills/ui-ux-pro-max/scripts/generate-catalog-summary.py --check
& $python skills/ui-ux-pro-max/scripts/evaluate-relevance.py
& $python -m unittest discover -s skills/ui-ux-pro-max/scripts/tests -q
& $python scripts/smoke_skills.py --node '<Node 的已验证绝对路径>'
```

audit 生成分类目录、逐项审查和静态 JSON；修改人工源后重新生成，避免手改派生文档。check_docs 检查当前入口和文档的本地链接，并核对 README、README-EN 里手写的技能数量是否与 `catalog.json` 一致——这两处是手写的，改数量忘了同步就会 stale。它不检查历史快照、上游技能参考或远程链接。已有超长入口和引用线索会作为提示保留。

CI 在 Ubuntu 和 Windows 上运行这些离线检查、UI/UX 数据校验、快照与相关性门禁、技能内 unittest，以及 Windows 临时目录里的安装器回归。`prompt-optimizer` 的静态审计测试在根 `tests/` 中执行。CI 不需要任何模型密钥，不调用付费 API、不连接数据库、不启动浏览器测试。

技能里的测试并不全部属于仓库维护测试；能被 CI 收集的只是已提交的离线契约。UI/UX 的字体、图标、快照与相关性测试已经接入维护脚本，但真实上游刷新仍需要显式输入、凭据和人工审查。局部数据/工具检查通过不等于所有技能已做生产验证；逐项审查、验证记录和真实模型结果由维护者在内部保存。

合并或归档技能前，先检查调用者、迁移必要资源与署名、验证验收场景，再更新 manifest/catalog。保留 `skills/<name>/` 稳定路径，分类通过索引完成。归档内容默认不安装。

## 规则由谁保证

文字规则只有绑到执行器才算数。下表是每条规则的实际守卫；「仅靠人」那几行就是当前的缺口，不必假装有检查。

| 规则 | 执行器 | 失败表现 |
|---|---|---|
| 新技能必须登记来源，`derived` 必须写贡献 | `audit_skills.py --check`（`provenance-*`） | error |
| 每项技能都要有人工审查条目、名称唯一 | `audit_skills.py --check`（`uncatalogued-skill`、`duplicate-catalog-name`） | error |
| `manifest.json` 与 `skills/` 目录一一对应，预设成员必须存在 | `audit_skills.py --check`（`manifest-coverage`、`preset-unknown-skill`） | error |
| 分类、枚举字段、合并目标必须合法 | `audit_skills.py --check`（`unknown-category`、`invalid-enum`、`unknown-merge-target`） | error |
| `catalog.json` 的证据引文仍能在源文件里找到 | `audit_skills.py --check`（`stale-evidence`） | error |
| 派生文档不手改：`ATTRIBUTION.md`、`docs/catalog.md`、`SKILL.md` 来源区块 | `audit_skills.py --check`（生成内容漂移） | 报 stale，需 `--write` 重生成 |
| 文档本地链接不断，README 手写技能数不过期 | `check_docs.py` | error |
| 文档检查脚本自身的行为 | `tests/test_check_docs.py` | CI 失败 |
| 安装器与 preset 行为 | `tests/test_install.py`（Windows PowerShell 5.1 单独跑一次） | CI 失败 |
| `.sh` 语法、可执行位，CRLF 敏感文件保持 LF | `.gitattributes` + CI 的 Linux 任务（`bash -n`、`git ls-files`） | CI 失败 |
| UI/UX 数据、快照、相关性 | `validate_data.py`、`generate-catalog-summary.py --check`、`evaluate-relevance.py` | CI 失败 |
| 技能内离线契约 | `unittest discover -s skills/ui-ux-pro-max/scripts/tests`、`smoke_skills.py`（含 `skill-discovery` CLI 冒烟） | CI 失败 |
| 评估案例文件格式与唯一 ID | `tests/test_evals_contract.py` | CI 失败 |
| 技能 description 触发词重叠检查 | `skills/agent-evals/scripts/check_trigger_overlap.py`（可选门禁 `--fail-above`） | 默认提示，设阈值时可失败 |
| 内部资料不进公开仓库 | CI `records-guard`（当前树 + 全部历史）、记录仓库 `sync-records.ps1` | CI 失败 |
| 技能正文长度与字节可控 | `audit_skills.py --check`（`large-entrypoint`、`heavy-entrypoint`） | warning，不阻塞 |
| 提交信息不写账号、机器路径、真实用量 | 无执行器 | 仅靠人 |
| 收尾在记录仓库跑 `sync-records.ps1` | 无执行器 | 仅靠人 |
| 技能是否真的对任务有效 | 无执行器；`catalog.json` 的价值判断来自内容审查 | 仅靠人 |

新增一条规则时先想清楚它落在哪一行。落不进任何执行器的，就写进这张表并标「仅靠人」，别让它看起来像已经有人守。
