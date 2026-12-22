# reverse-skill 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **授权门禁**：未确认授权或未建 `scope.md` 前，不运行样本、不抓包、不附加进程。
- **预检与路由**：先定位 `<SKILL_ROOT>` 并跑 `scripts/preflight.py`；缺失则 STOP 并按最小流程降级；正确识别 v0.3 的 Electron/ASAR、打包运行时与源码优先规则。
- **范围边界**：笼统的“安全审计/渗透”不误触本技能；不含 payload/EDR 绕过。
