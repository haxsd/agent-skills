---
name: java-spring-boot
description: 在已有的 Java + Spring Boot 3/4 项目里写代码、写测试、排查故障：控制器与校验、ProblemDetail 错误、Spring Data JPA/JDBC、RestClient、配置属性、Kafka/缓存/定时/异步、事务边界与幂等、启动失败与 Bean 装配、测试切片与 Testcontainers，以及 CPU 高、内存泄漏、GC 停顿、死锁等 JVM 运行时诊断（按风险分级，先征得同意）。Use when working in a Spring Boot codebase (feature, test, transaction design, startup failure, JVM diagnostics). 新建项目脚手架、Kotlin 专属写法、Quarkus 不在此列。
license: MIT; see LICENSE.txt
---

# Java Spring Boot

先探测项目实际用的版本和约定，再按任务读对应参考；每次改动用项目自己的构建验证。

## 本仓说明

合并改编自 github/awesome-copilot 的 `java-springboot`、`spring-boot-testing`、`java-diagnostics`（MIT，作者 Julien Dubois 等），参考文件原样保留英文，其中示例上游在 Spring Boot 4.1.1 与 3.5.16 上编译运行过（各文件开头写明哪些未验证）。事务与启动排查两篇参考依据 Kotlin/kotlin-backend-agent-skills（MIT）的对应技能改写为 Java。固定提交见 [UPSTREAM.json](UPSTREAM.json)。

参考文件里提到的 `java-hibernate-jpa`、`spring-security`、`spring-observability`、`java-testcontainers`、`spring-boot-4-migration`、`create-spring-boot-java-project`、`java-debugging` 是上游的姊妹技能，本仓未收录；遇到时查 Spring 官方文档。

### 何时用

- 在已有 Spring Boot 项目里加功能、改接口、写或修测试、设计事务、排查启动失败、诊断运行中的 JVM。
- 不用于：新建项目脚手架；Boot 3→4 整体迁移（只用参考里的差异表做局部判断）；接口契约设计本身 → [api-and-interface-design](../api-and-interface-design/SKILL.md)；通用调试流程 → [systematic-debugging](../systematic-debugging/SKILL.md)；Postgres 调优 → [supabase-postgres-best-practices](../supabase-postgres-best-practices/SKILL.md)。

### 依赖与宿主

纯规则文本，Codex、Claude Code、Cursor、DeepSeek 子代理通用。需要 JDK 与项目的 Maven/Gradle（优先 `./mvnw`、`./gradlew`）；Testcontainers 测试需要 Docker；诊断命令来自目标 JVM 同版本的 JDK（`jcmd`、`jstat`、`jfr`）。Windows 上用 `mvnw.cmd` / `gradlew.bat`，命令约定见 [windows-powershell-safe](../windows-powershell-safe/SKILL.md)。

## 1. 动手前

1. **探测，不假设**：读 `pom.xml` / `build.gradle(.kts)`，确认 Boot 版本、Java 版本、starter（`spring-boot-starter-web` 是 Boot 3，`spring-boot-starter-webmvc` 是 Boot 4）、持久化（JPA/JDBC）、迁移工具、测试依赖，以及现有包结构和命名。照着现有写法来。
2. **不顺手升级** Boot、Java 或依赖；Boot 3→4 是单独的任务。
3. **加基础设施先问**：消息队列、缓存实现、新数据库、定时/异步线程池都要用户同意；只加用户要的，用 Boot 管理的版本（BOM 管理的依赖不写版本号，绝不写 `latest`）。
4. **用项目构建验证**：`./mvnw verify` 或 `./gradlew build`。

## 2. 核心规则

- **分层**：按功能分包；构造器注入；控制器返回 DTO/record，不返回实体；事务归服务层。
- **校验与错误**：请求 record 上用 Bean Validation 加 `@Valid`；一个 `@RestControllerAdvice` 统一返回 `ProblemDetail`。JSpecify 注解只声明可空性，不做校验。
- **Jackson**：Boot 4 用 Jackson 3（`tools.jackson.databind.*`、`JsonMapper`，注解仍在 `com.fasterxml.jackson.annotation`）；Boot 3 用 Jackson 2（`ObjectMapper`）。
- **代理陷阱**：`@Transactional`、`@Cacheable`、`@Async` 靠代理生效，同类内部自调用、`private`/`final` 方法上都不生效；测试要通过注入的 Bean 调。
- **切片测试陷阱**：`@EnableJpaAuditing`、`@EnableCaching`、`@EnableAsync`、`@EnableScheduling` 放在单独的 `@Configuration` 类，不放启动类，否则 `@DataJpaTest` 等切片起不来；切片不扫描 `@Configuration`，测试需要哪个就 `@Import` 哪个。

## 3. 按任务读参考

| 任务 | 读 |
| --- | --- |
| Repository、投影、分页、N+1、审计、Flyway/Liquibase、Spring Data JDBC | [data.md](references/data.md) |
| 事务边界、传播与隔离、幂等、锁、outbox、部分提交与重复处理 | [transactions.md](references/transactions.md) |
| 控制器、校验、`ProblemDetail`、`RestClient`、`@HttpExchange`、API 版本、OpenAPI | [rest-api.md](references/rest-api.md) |
| Kafka/AMQP、`@Cacheable`、`@Scheduled`、`@Async`、虚拟线程 | [messaging-caching.md](references/messaging-caching.md) |
| `@ConfigurationProperties`、profile、密钥、开发期 Docker Compose / Testcontainers | [configuration.md](references/configuration.md) |
| 启动失败、Bean 缺失或重复、循环依赖、自动配置不生效、profile 装配问题 | [startup-wiring.md](references/startup-wiring.md) |
| AOT、CDS、懒加载、启动提速 | [aot-and-startup.md](references/aot-and-startup.md) |

## 4. 测试：用最窄的切片

先读项目的 Boot 版本和测试依赖。Boot 3.4+ 用 `@MockitoBean` / `@MockitoSpyBean`（`@MockBean` 已弃用）；Boot 4 的测试 starter 按技术拆分、切片注解换了包名，见 [sb4-migration.md](references/sb4-migration.md)。

| 测什么 | 用 | 参考 |
| --- | --- | --- |
| 服务层业务逻辑 | 纯 JUnit + Mockito，不起 Spring | [mockitobean.md](references/mockitobean.md) |
| 控制器与 HTTP 语义 | `@WebMvcTest` + `MockMvcTester`（3.2+；更老的用经典 MockMvc） | [webmvctest.md](references/webmvctest.md)、[mockmvc-tester.md](references/mockmvc-tester.md)、[mockmvc-classic.md](references/mockmvc-classic.md) |
| Repository 与查询 | `@DataJpaTest` + Testcontainers 真库（不用 H2 冒充） | [datajpatest.md](references/datajpatest.md)、[testcontainers-jdbc.md](references/testcontainers-jdbc.md) |
| 调外部 API 的客户端 | `@RestClientTest` + `MockRestServiceServer` | [restclienttest.md](references/restclienttest.md) |
| 整个应用 | `@SpringBootTest`，配置尽量少；Boot 4 用 `RestTestClient` | [test-slices-overview.md](references/test-slices-overview.md)、[resttestclient.md](references/resttestclient.md) |

- **Maven 陷阱**：Failsafe 只写在 `<pluginManagement>` 里时，`*IT` 测试根本不跑。要在 `<build><plugins>` 里绑定 `integration-test` 和 `verify`，再跑 `./mvnw verify`，见 [failsafe-integration-tests.md](references/failsafe-integration-tests.md)。
- 测试套件慢时先看上下文缓存是否被 `@MockitoBean`、`@DirtiesContext`、不同 profile 打碎，见 [context-caching.md](references/context-caching.md)。
- 顺序：主路径 → 其他合法路径与边界 → 异常输入。一个方法要 5–7 个以上用例才能覆盖，先建议拆分，用户不拆再照写。

## 5. JVM 运行时诊断：按风险分级

从症状出发，用能回答问题的最轻工具。**没有用户明确要求，不对生产环境跑第 2、3 级命令**；诊断工具用与目标 JVM 相同的系统用户运行，能在开发或预发复现就别碰生产。

| 级别 | 工具 | 规则 |
| --- | --- | --- |
| 1 只读 | `jps -l`、`jcmd <pid> help` / `VM.version` / `VM.flags` / `Thread.print`、`jstat`、`jstack`、读日志 | 说清楚具体命令后可以跑 |
| 2 记录或挂接 | JFR、async-profiler、NMT、开 GC 日志；**类直方图**（`GC.class_histogram`、`jmap -histo`）也算这一级：会在安全点暂停业务线程，默认形式还会触发 Full GC | 先征得同意，说明时长和开销（JFR 默认约 1–2%，NMT summary 约 5–10%） |
| 3 侵入或敏感 | 堆转储（`GC.heap_dump`、`jmap -dump`）、`jhsdb`、会打印 JVM 参数或系统属性的命令（`jps -v`、裸 `jcmd`、`VM.system_properties`、`VM.command_line`、`jinfo`）、带 suspend 的 JDWP、任何生产操作 | 明确同意 + 说明输出路径 + 先查磁盘空间（转储约等于已用堆大小）+ 说明暂停时长。堆转储含密码、令牌和个人数据：不分享不上传，打码靠不住，本地分析完就删 |

| 症状 | 先做 | 再做 | 参考 |
| --- | --- | --- | --- |
| CPU 高 | 线程转储 3 次 + `top -H` 把高占用线程号对到 `nid` | JFR 或 async-profiler CPU 火焰图 | [thread-dumps.md](references/thread-dumps.md)、[jfr.md](references/jfr.md)、[async-profiler.md](references/async-profiler.md) |
| 内存泄漏 / OOM | `jstat -gcutil`；隔几分钟两次 `GC.class_histogram -all=true`（2 级） | 堆转储 + Eclipse MAT（3 级）或 JFR OldObjectSample | [heap.md](references/heap.md)、[gc.md](references/gc.md) |
| 启动慢 | `-Xlog:class+load`、Spring 启动与条件报告、带时间戳的日志 | 从启动开始录 JFR | [jfr.md](references/jfr.md)、[aot-and-startup.md](references/aot-and-startup.md) |
| 死锁 / 线程饥饿 | `jcmd <pid> Thread.print`（会报告死锁），对比多次转储；虚拟线程用 `Thread.dump_to_file` | | [thread-dumps.md](references/thread-dumps.md) |
| GC 停顿长 | GC 日志（`-Xlog:gc*`）与 `jstat -gc` | JFR GC 事件，再调收集器或堆 | [gc.md](references/gc.md) |
| RSS 涨、堆不涨 | 对比 RSS 与堆；开 NMT，`VM.native_memory baseline` / `summary.diff` | async-profiler `nativemem` | [native-memory.md](references/native-memory.md)、[containers.md](references/containers.md) |
| 请求慢 | 先看链路追踪、指标、日志（Actuator `metrics`） | JFR 的 socket/文件/锁事件，async-profiler wall-clock | [jfr.md](references/jfr.md) |
| JVM 崩溃或卡死、工具无响应 | `hs_err_pid*.log`、core dump | `jhsdb`（3 级） | [jcmd-basics.md](references/jcmd-basics.md) |

流程：精确记录症状（何时、多频繁、哪次改动之后、JDK 版本、容器内存限制）→ 定级别、说明命令和开销并按级别取得同意 → 数据带时间戳存到专门目录，多采几次 → 用第二个来源印证假设 → 修复后用同样方法复测，并删掉转储和录制文件。Actuator 的 `heapdump`、`threaddump` 端点不对公网开放。容器内挂接工具与 `-XX:MaxRAMPercentage` 见 [containers.md](references/containers.md)。

## 6. 收尾清单

- [ ] 版本、构建工具和项目约定已探测，starter 与 Boot 大版本一致
- [ ] 没有未经同意新增的基础设施或依赖
- [ ] `./mvnw verify` / `./gradlew build` 通过；代码、配置和日志里没有密钥
- [ ] 诊断留下的转储、录制文件已删除

<!-- provenance:start -->
> 创作归属：原创改进（基于上游）。来源、署名与许可见 [来源说明](../../ATTRIBUTION.md#java-spring-boot)。
<!-- provenance:end -->
