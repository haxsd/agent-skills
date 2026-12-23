# suggesting-rules 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **触发门槛**：仅在重复纠正 2 次以上时提议沉淀规则，单次反馈不永久化。
- **宿主落点与维护**：按当前宿主写入 `AGENTS.md`/`CLAUDE.md`/`.cursor/rules/`，先查重再更新；支持从零编写或精简整份指令文件。
