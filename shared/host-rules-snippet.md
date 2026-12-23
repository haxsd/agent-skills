# 宿主全局规则可直接粘贴片段（Host Rules Snippet）

`SKILL.md` 依赖宿主按任务描述命中加载；下面这几类**每次会话都必须遵守**的高频纪律，建议直接粘贴到宿主的常驻规则文件（Claude Code `CLAUDE.md`、Codex/Cursor/Antigravity `AGENTS.md` 或 `~/.cursor/rules/`），不要只靠单次技能触发。

```markdown
## 等待与后台任务
- 后台长命令且当前无并行任务时，直接结束回合等待完成通知；**不要**轮询或 `Start-Sleep` / `sleep`。
- 等外部条件（端口、文件、服务就绪）用短间隔轮询并设上限，命中即停；不要用固定 `sleep` 猜时长。

## PowerShell 5.1 安全调用
- Windows PowerShell 5.1 禁用 `&&` / `||`；用 `;` 加 `$LASTEXITCODE` / `$?` 判断。
- 需要 `python` 时优先使用已验证的绝对路径，避免命中 WindowsApps `python3.exe` 占位符。
- 含非 ASCII 字符的 `.ps1` 脚本保存为带 UTF-8 BOM 的 UTF-8，避免英文/ANSI Runner 解析炸裂。

## 上下文与输出效率
- 独立搜索/读取/编辑合并并行执行；优先用项目既有构建/检查脚本验证。
- 大段日志只截取相关上下文（约 20~40 行），不整份倾倒；收尾先给结论，明细按需展开。
- 修改全局规则/技能/配置前先征得明确同意；不把临时反馈永久写成全局规则。
```

完整准则与反例见 [token-efficiency-rules.md](token-efficiency-rules.md)、[waiting-and-async](../skills/waiting-and-async/SKILL.md) 与 [windows-powershell-safe](../skills/windows-powershell-safe/SKILL.md)。
