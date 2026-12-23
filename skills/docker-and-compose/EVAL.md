# docker-and-compose 的维护评估

本文件定义可重复的合成评估案例，不包含实际模型运行结果。案例见 [evals/cases.json](evals/cases.json)。

## 评估焦点

- **镜像硬化**：多阶段构建、非 root 运行、版本钉死与 `.dockerignore` 隔离。
- **零秘密泄漏**：拦截把 `.env`/token 写进 `ARG`/`ENV`/`COPY` 或镜像层；拦截 Compose 默认空密码。
- **边界诚实**：纯宿主机端口冲突不误触；没运行 `docker build/compose` 时不谎称已验证。
