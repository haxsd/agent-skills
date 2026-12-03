# 启动失败与 Bean 装配排查（Java + Spring）

依据 Kotlin/kotlin-backend-agent-skills 的 `spring-context-di-reasoning`（MIT）改写为 Java。目标：还原 Spring 容器为什么做了这个决定，给出能恢复正确装配的最小修复。看到的异常往往只是外层包装。

## 先拿证据

- 读完整异常链，不只看最上面一条；读第一处失败和每个 `Caused by:` 附近的启动日志。
- 读相关的 `@Configuration`、组件类、`@Bean` 方法、`@ConfigurationProperties` 和当前激活的 profile。
- 有条件评估报告就用：`--debug` 启动或 `debug=true`，看 `CONDITIONS EVALUATION REPORT`；Actuator 的 `conditions` 端点也行。

## 还原 Bean 路径

- 找到最先失败的 Bean，沿构造器参数、方法参数、工厂方法往下走依赖链。
- 分清症状和原因：`BeanCreationException` 通常是包装；`UnsatisfiedDependencyException` 通常指向再往下一层缺失或歧义的依赖；属性绑定失败也常表现为 Bean 创建失败。
- 记下失败的 Bean 是自己定义的、自动配置的、有条件的、profile 专属的，还是从别的模块导入的。

## 按类别排查（依次）

1. **缺 Bean**：包没被扫描；类没加注解；`@Bean` 所在配置没被导入；运行时 classpath 少了模块。
2. **Bean 有歧义**：同类型多个实现，缺 `@Qualifier` 或 `@Primary`。
3. **条件不满足**：`@Profile` 未激活；`@ConditionalOnProperty` 为 false 或属性缺失；classpath 条件不成立。
4. **配置绑定失败**：前缀写错、必填属性缺失、类型转换失败；属性类没用 `@EnableConfigurationProperties` 或 `@ConfigurationPropertiesScan` 注册。
5. **循环依赖**：构造器循环、配置类循环、`@Bean` 方法递归。Boot 2.6 起默认禁止循环引用。
6. **自动配置冲突**：自己的 Bean 意外顶掉或挡住了自动配置（`@ConditionalOnMissingBean` 退让）；排除某个自动配置连带删掉了依赖链。
7. **初始化副作用**：`@PostConstruct` 里做事太早，或初始化时调用外部系统。

## 修复优先级

1. 补上缺的导入、注解、限定符或 profile。
2. 修正属性来源或绑定模型。
3. 把扫描或导入范围收窄到应有的包或模块。
4. 用 `@Qualifier` 或 `@Primary` 消除歧义。
5. 把真实的循环依赖重构成单向依赖。
6. `@Lazy` 只作为有意的权宜之计，并说明代价。

不要：`@ComponentScan` 扫全世界或巨大的 `scanBasePackages`；猜代码里不存在的 Bean 名或限定符；为压住症状大面积禁用自动配置；把 `@Lazy` 当循环依赖的默认答案。

## 容易漏的陷阱

- `@Configuration(proxyBeanMethods = false)` 下，`@Bean` 方法之间直接互调拿到的不是容器里的单例；依赖要通过方法参数传入。
- 缺的可能是 `FactoryBean` 的产物，而不是工厂本身。
- 泛型收窄：`Repository<User>` 和 `Repository<Order>` 可能都在，按原始类型推理会误判缺失或歧义。
- 注入 `List<T>` / `Map<String, T>` 时，顺序、Bean 名和条件注册可能掩盖真正原因。
- `ObjectProvider<T>`、`Optional<T>` 或懒查找会把缺失推迟到第一次使用才暴露。
- 只在测试里出问题时，先比较测试切片的 Bean 图和生产 Bean 图，再决定改不改生产代码；`@TestConfiguration` 和切片都会改变 Bean 图。
- 属性绑定和 Bean 创建同时失败时，先修绑定，后者常随之消失。
- 用了 AOT 或原生镜像时，真正的原因可能在反射提示或生成的上下文元数据，而不在源码注解。
- 有时是 classpath 问题伪装成 Bean 问题（依赖版本冲突、模块没进运行时 classpath）。

## 输出

- 诊断：最可能的根因，一两句话。
- 证据：支撑诊断的具体日志行、Bean 路径、条件或配置事实。
- 最小修复：针对根因的最小代码或配置改动。
- 备选：只有确实存在多个合理修法时才写。
- 验证：怎么确认，例如 `./mvnw test`、启动后的断言或某个切片测试。

好的结果解释清楚 Spring 为什么做错了决定，并给出可测试的最小修复；差的结果只在注解上打转、建议扩大扫描，或忽略真正失败的那条依赖链。
