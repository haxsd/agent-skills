---
name: excalidraw-diagrams
description: "用本地 @excalidraw/cli 把 .excalidraw JSON 渲染成 PNG（无需账号），适合架构图、流程图、示意图；画前先判断要不要画、选对图型并删到最简。Triggers: Excalidraw、架构图、流程图、示意图、框图、diagram、render excalidraw、excalidraw to png。"
license: Complete terms in LICENSE.txt
---

# Excalidraw Diagrams

用 `.excalidraw` JSON 描述图形，再用本地 CLI 渲染成 PNG。产物是**结构化示意图**
（框、线、箭头、标签），不是海报或艺术构图。

## 依赖与运行条件

- Node.js **22 或更高**（低版本会在启动阶段直接报错）。
- 本机已安装 Chrome / Edge / Chromium，或 Firefox。**CLI 不会下载浏览器**，
  它复用本机已安装的浏览器。
- 调用方式二选一：
  - `npx @excalidraw/cli ...`（无需预装，首次会拉包）
  - 全局安装后直接用 `excalidraw ...`

```bash
node --version          # 期望 v22+
npx @excalidraw/cli render --help
```

## 硬性约束

1. **默认只走本地 render 路径。** 标准调用就一条：

   ```bash
   excalidraw render drawing.excalidraw --out drawing.png
   # 或
   npx @excalidraw/cli render drawing.excalidraw --out drawing.png
   ```

2. **默认不启用 Excalidraw+ workspace API**（`login` / `scenes` / `collections`
   一类云端命令）。本 skill 不提供这些命令的操作步骤。仅当用户**明确要求**
   使用 workspace，且环境里**已经配好 API key** 时，才可以提一句「这需要
   workspace API」并由用户自己提供凭据；不要主动引导注册或登录。

3. 不要把「上传到云端」「分享链接」当作交付物。交付物是本地 PNG 文件。

## 渲染命令与常用选项

```bash
excalidraw render <input.excalidraw> --out <output.png> [options]
```

| 选项 / 变量 | 作用 |
| --- | --- |
| `--out <path>` | 输出 PNG 路径（也可用 `-` 写到 stdout） |
| `--scale <n>` | 缩放倍率，导出高清图时用（如 `--scale 2`） |
| `--theme light\|dark` | 渲染主题 |
| `--transparent` | 透明背景，适合贴进文档或幻灯片 |
| `--browser-path <path>` | 指定浏览器可执行文件 |
| `EXCALIDRAW_BROWSER_PATH` | 等价的浏览器路径环境变量 |
| `EXCALIDRAW_NO_UPDATE_NOTIFIER` | 置 `1` 关闭更新提示，脚本里更干净 |

脚本化调用的典型写法：

```bash
EXCALIDRAW_NO_UPDATE_NOTIFIER=1 \
excalidraw render drawing.excalidraw --out drawing.png --scale 2
```

## 文件格式：最小 element JSON

`.excalidraw` 文件是一个 JSON 对象，顶层字段：

- `type`: 固定 `"excalidraw"`
- `version`: 数字，示例用 `2`
- `elements`: 元素数组，**顺序即绘制顺序**
- `appState`: 画布状态，最小可用 `{ "viewBackgroundColor": "#ffffff" }`
- `files`: 图片资源，无图片时给 `{}`

### rectangle / text / arrow

常用三种元素：

- **rectangle**：框。需要 `x/y/width/height`、描边与填充色。
- **text**：标签。关键字段是 `text` / `originalText` / `fontSize` / `fontFamily`。
  **中文必须用 `"fontFamily": 5`（CJK）。** 用默认手写体（`1`）渲染中文会缺字。
- **arrow**：连线。用 `points` 表示相对位移；`endArrowhead: "arrow"`。

完整可渲染示例见 `references/minimal-scene.json`，可直接：

```bash
excalidraw render references/minimal-scene.json --out /tmp/minimal.png
```

编写复杂图时，先列节点与连线，再填 JSON；不确定字段时对照该最小示例扩写，
不要臆造 CLI 不认识的顶层字段。

## 先想清楚画什么（画之前）

规则借鉴 cathrynlavery/diagram-design（MIT，见 `NOTICE.txt`），只取取舍原则，不含其模板与样式。

1. **先问要不要画**：一段写清楚的话、要点列表或三列表格能说清，就不画。只是罗列事物用表格；只有属性变化的前后对比用表格，拓扑变了才画前后两张图；只有一个框的「图」直接写成一句话。
2. **先定读者要看懂什么，再定图型**：

   | 读者要看懂… | 用 |
   | --- | --- |
   | 一个时刻的组件和连接 | 架构图 |
   | 带分支的判断逻辑 | 流程图 |
   | 参与方之间按时间先后的消息 | 时序图 |
   | 状态、迁移和条件；一个对象经历的阶段、等待、重试、取消和终态 | 状态机 |
   | 实体、字段和关系 | ER / 数据模型 |
   | 跨角色的流程和交接 | 泳道图 |
   | 数据经过各环节、谁在每步做什么；多路汇入有限处理能力的瓶颈 | 数据流图 |
   | 上下级 / 包含关系 | 树 / 嵌套框 |
   | 分层抽象；按执行位置归组的控制项 | 分层图 |
   | 谁依赖谁，含树表达不了的汇入和环 | 依赖图 |
   | 时间上的事件或阶段 | 时间线 |
   | 哪些路径跨过信任边界、哪些被挡住 | 带边界的架构图 |

   两种图型都像能用时，选读者最关心的那条主轴，不要把两种画法叠在一张图里。
3. **删到删不动为止**：每个节点代表一个独立概念，总是一起出现的两个节点合成一个；布局已经看得出的关系不画线；颜色或形状已经表达的标签不写。图不是加满才完成，而是没有可删的才完成。
4. **复杂度上限**：每张图最多 9 个节点、12 条箭头、2 处注释；超了就拆成「总览 + 细节」两张。目标密度大约 4/10：技术上完整，不用说明书也看得懂。
5. **强调色只给 1–2 个焦点**：其余用中性色。想给 4 个节点上强调色，说明还没想清楚焦点是谁。不用阴影、发光、大圆角和所有节点一模一样的框。
6. **画前一句话说明计划**：图型、要删掉或拆出去的内容。用户能回话就让他先改方向；不能就照做并在交付时写明假设。

## 协作流程（复杂图必走）

1. 主代理按上一节定好图型并删减后，写清节点清单、连线关系、每个框的中文标签和 1–2 个焦点。
2. 把这份规格交给 **ds（deepseek-flash）** 起草完整 `elements` JSON。不要用 v4-pro。
3. 主代理逐项核对：坐标是否重叠、箭头起止是否落在框边上、
   **中文标签是否用了 `fontFamily: 5`**、`id` 是否唯一。
4. 渲染后**目视检查 PNG**：文字有没有出框、箭头有没有指错、有没有元素被压住，再过一遍上一节的删减检查。
5. 有问题就改 JSON 重渲染，不要靠改截图硬凑。

## 与其它 skill 的分工

- 本 skill：结构化示意图（框 + 线 + 箭头 + 标签），可复现、可版本管理。
- `canvas-design` / `design`：海报、封面、艺术构图、版式设计，走视觉设计路线。
- 需要「好看的设计感配图」→ 交给设计类 skill；需要「能对齐、能改的架构图」→ 用本 skill。

## 失败排查

| 现象 | 原因 / 处理 |
| --- | --- |
| 找不到浏览器 / launch 失败 | 本机没有受支持的浏览器。安装 Chrome/Edge/Chromium 或 Firefox；或用 `--browser-path` / `EXCALIDRAW_BROWSER_PATH` 指到可执行文件 |
| Node 版本过低报错 | 升级到 Node.js 22+，切换版本后再跑 |
| JSON 解析失败 | `elements` 语法错误或尾逗号。用 `python -m json.tool x.excalidraw` 先校验 |
| 中文显示为方块 / 缺字 | `fontFamily` 不是 `5`。中文文本统一改成 `5` |
| 输出空白图 | 元素坐标全在可视区外，或 `elements` 为空；检查 x/y 与 width/height |
| 输出被截断 | 元素超出画布范围；调整坐标，或配合 `--scale` / `--max-width` / `--max-height` |

## 许可

CLI 本体为 MIT（`@excalidraw/cli`）。本 skill 文本由本仓库维护，条款见 `LICENSE.txt`；「先想清楚画什么」一节借鉴 diagram-design（MIT），署名与许可见 `NOTICE.txt` 与 `LICENSES/`。
固定参考的上游 commit 见 `UPSTREAM.json`（不 vendoring CLI 源码）。

<!-- provenance:start -->
> 创作归属：原创改进（基于上游）。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#excalidraw-diagrams)。
<!-- provenance:end -->
