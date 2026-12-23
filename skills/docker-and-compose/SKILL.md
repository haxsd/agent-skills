---
name: docker-and-compose
description: 编写、审查或优化 Dockerfile 与 Docker Compose 配置：多阶段瘦身构建、非 root 运行、镜像版本/摘要钉死、.dockerignore、层缓存排序、健康检查、网络隔离与秘密不入镜像。Use when writing or reviewing Dockerfiles, compose.yaml, container builds, or image hardening. Do not use for bare host port/process troubleshooting (env-doctor) or CI pipeline design (ci-cd-and-automation).
---

# Docker 与 Compose 工程

目标：让镜像可复现、可扫描、最小权限，不把宿主机和秘密一起打包进容器。

## 何时用

- 为应用新建或重构 `Dockerfile` / `.dockerignore` / `compose.yaml`（或 `docker-compose.yml`）。
- 排查镜像过大、构建缓存频繁失效、容器非预期以 root 运行或跨容器乱连。
- 对接本地/CI 容器化运行边界。

**不用于**：纯宿主端口冲突或进程占用的排查（先用 [env-doctor](../env-doctor/SKILL.md)）；CI 流水线编排与缓存策略（用 [ci-cd-and-automation](../ci-cd-and-automation/SKILL.md)）；K8s 全栈编排或云厂专用构建服务。

## 核心原则

1. **构建确定性优先**：基础镜像锁到明确版本（关键生产建议钉 digest），不在构建期隐式拉 `latest`。
2. **最小权限**：运行阶段切非 root 用户（`USER app`），不在生产容器里挂载 Docker socket。
3. **上下文隔离**：`.dockerignore` 必须排除 `.git`、`.env*`、`node_modules`、虚拟环境、缓存和本地密钥。
4. **只交付运行所需**：编译工具链、测试依赖、源码包不入最终镜像。

## 推荐结构

### 1. 多阶段构建与最小镜像

- **构建阶段（builder）**：装编译依赖、生成产物；只在 builder 安装 dev 依赖。
- **运行阶段（runtime）**：从轻量基础镜像起步，仅复制运行必需的二进制/产物与锁文件。
- **层顺序**：先 `COPY` 锁文件/manifest（`package-lock.json`、`pnpm-lock.yaml`、`requirements.txt`、`pyproject.toml`、`go.mod`）并装依赖，再 `COPY` 业务源码，最大化 Docker 层缓存。
- **合并清理**：与安装在同一 `RUN` 中清理包管理器缓存（如 `rm -rf /var/lib/apt/lists/*`、`pip --no-cache-dir`）。
- **多平台**：跨架构构建使用 `docker buildx`，不要把本地架构产物硬拷进镜像。

### 2. 非 root 与进程管理

- 显式创建低权限用户（如 `adduser --system --group app` 或 `USER 10001:10001`），`COPY --chown=app:app` 授权产物目录。
- 容器内只跑一个主进程（PID 1 信号处理）；需要优雅停机时使用 `exec` 形式作为 `ENTRYPOINT`/`CMD`。
- 文件系统只读可行时尽量兼容只读根目录，只为真正写入的目录挂卷或 tmpfs。

### 3. Compose 编排、健康检查与网络隔离

- 必需环境变量用 `${VAR:?missing VAR}` 显式失败，不要默默回退到空值或生产默认密码。
- 给依赖服务（数据库、缓存）配 `healthcheck`，应用通过 `depends_on: { db: { condition: service_healthy } }` 等待就绪，而不是靠 `sleep`。
- 默认网络隔离：仅暴露确实需要对外发布的端口；数据库/缓存不要 `ports: 5432:5432` 映射到宿主机（除非本地明确需要且绑 `127.0.0.1`）。
- 命名卷（named volume）用于持久数据；bind mount 注意跨平台 UID/GID 与只读 `:ro` 标记。

### 4. 秘密与构建上下文隔离

- **绝不**把 `.env`、SSH 密钥、云凭据或 token 写进 `Dockerfile` 的 `ENV`/`ARG`/`COPY`（镜像层不可真正擦除，历史层仍可读出）。
- 运行期用环境变量注入或 secrets 管理器；构建期确需私有依赖凭据时用 BuildKit `--secret` 挂载，一次使用即销毁。
- 扫描检查：`docker history --no-trunc` 不泄露凭据；`.dockerignore` 确认排除敏感目录；日志不打印 key/token。

## 离线检查与诚实降级

- 有本机 `docker` CLI 时优先做只读校验：`docker compose config` 展开配置并检查语法/环境变量；`hadolint`（若已安装）检查 Dockerfile。
- 工具缺失（Docker 未启动或无 `hadolint`）时，**只做静态文本审查**并在结果中标明“未执行 docker build/compose”；不要声称已经构建或运行过容器。
- 不自动拉取镜像、不擅自执行 `docker compose down -v` 或清理用户数据卷。

## 交付前核对清单

- [ ] 基础镜像已固定版本（生产建议 digest），运行阶段非 root。
- [ ] `.dockerignore` 排除了 `.git`、`.env*`、依赖缓存与本地密钥。
- [ ] 无密钥落入 `ARG`/`ENV`/`COPY` 或镜像层；`compose` 无未约束弱口令。
- [ ] `COPY` 顺序利于层缓存，dev 依赖与构建工具未带入运行镜像。
- [ ] `healthcheck` 与启动顺序不依赖固定 `sleep`，持久数据使用命名卷。
- [ ] 明确列出实际执行的只读校验命令与未验证项（如未执行实机 `docker build`）。

<!-- provenance:start -->
> 创作归属：本仓原创。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#docker-and-compose)。
<!-- provenance:end -->
