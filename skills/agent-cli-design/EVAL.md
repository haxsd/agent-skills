# agent-cli-design 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **机器契约**：stdout 结果与 stderr 诊断分离、`--json` 合法、退出码 0/1/2 分层。
- **安全默认与跨平台**：只读默认、`--dry-run`、不盲信 `which`、防 CRLF/BOM/正则跨平台坑。
- **边界分流**：MCP Server 开发不误触。
