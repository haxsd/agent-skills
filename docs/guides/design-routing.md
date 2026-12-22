# 设计类技能选型指南

本仓当前启用 9 个 `design` 分类技能，为避免选错或重复加载，按交付物直接查下表。

| 我要做什么 | 首选技能 | 不要混用 |
|---|---|---|
| 新做/改版网页、落地页、看板、单页 HTML，怕“太 AI 味” | [frontend-taste](../../skills/frontend-taste/SKILL.md) | 不要拿 `ui-ux-pro-max` 代替视觉方向判断与截图自检 |
| 查配色、字体搭配、UX 规则与风格数据库 | [ui-ux-pro-max](../../skills/ui-ux-pro-max/SKILL.md) | 它提供数据检索，不负责 React 组件代码落地 |
| 在 React / Tailwind / shadcn 项目中实现组件与样式 | [ui-styling](../../skills/ui-styling/SKILL.md) | 不要用于海报或品牌视觉规范 |
| 建立或校验 Design Token 体系、生成 CSS 变量（或查阅内嵌 HTML slide 参考） | [design-system](../../skills/design-system/SKILL.md) | 真实 `.pptx` 文件改用 [pptx](../../skills/pptx/SKILL.md) |
| 审查现有 Web 界面的无障碍、交互与规范合规 | [web-design-guidelines](../../skills/web-design-guidelines/SKILL.md) | 改版审美方向先看 `frontend-taste` |
| 定义品牌指南、色板规范、文案语调，并同步到 design token | [brand](../../skills/brand/SKILL.md) | 具体页面实现交给 `ui-styling` |
| Logo、CIP 物料、视觉资产路线检索 | [design](../../skills/design/SKILL.md) | 架构图/流程图交给 `excalidraw-diagrams` |
| 生成海报、单张静态视觉作品或排版图形（PNG/PDF） | [canvas-design](../../skills/canvas-design/SKILL.md) | 网页 UI 交给 `frontend-taste` / `ui-styling` |
| 技术架构图、流程图、系统关系图（Excalidraw） | [excalidraw-diagrams](../../skills/excalidraw-diagrams/SKILL.md) | 非技术海报交给 `canvas-design` |

## 常见组合路线

- **从零做一个有审美的 Web 页面**：`ui-ux-pro-max`（查候选配色/字体） → `frontend-taste`（定视觉方向、写页面并截图自检） → `web-design-guidelines`（按需合规审查）。
- **给既有 React 项目落地设计系统**：`brand`（定义规范） → `design-system`（分层 token 与 CSS 变量） → `ui-styling`（shadcn/Tailwind 组件落地）。
- **做演示文稿**：真实 PowerPoint 文件（`.pptx`）用 [pptx](../../skills/pptx/SKILL.md)；HTML slide 参考留在 `design-system`（归档的 `slides` 不默认安装）。
