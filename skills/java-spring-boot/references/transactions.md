# 事务边界与一致性（Java + Spring）

依据 Kotlin/kotlin-backend-agent-skills 的 `transaction-consistency-designer`（MIT）改写为 Java，示例已用 Spring Framework 6.2.12（Boot 3.5）和 7.0.0（Boot 4）编译通过（仓储与领域类型用桩）。目标：把事务边界放在业务不变量真正需要的地方，而不是注解最好写的地方；防止数据丢失、重复副作用和隐蔽的一致性问题。

## 先收集

- 业务流程逐步写出来；每一步动了哪些 Repository 和表。
- 现有 `@Transactional` 的位置、传播、隔离级别和异常处理。
- 流程里有没有 HTTP 调用、消息、定时任务、文件 I/O。
- 幂等、重试、并发要求。

## 把流程显式化

拆成改状态的步骤和副作用；标出哪些步骤必须一起原子提交、哪些可以异步；标出外部调用和可能重试的位置；写下绝不能被破坏的业务不变量（用户或下游绝不能看到的错误状态）。

## 决策规则

- 一个数据库事务只守一个一致性边界。
- 不要在事务里做网络调用：连接会一直被占着，外部失败还会把本地写入一起拖下水。
- 防重复请求：幂等键 + 唯一约束，由数据库兜底，应用逻辑只负责让冲突少见且报错清楚。
- 必须反映已提交状态的消息：用 outbox 表，或提交后再发（`@TransactionalEventListener(phase = AFTER_COMMIT)`）。
- 锁：低争用的更新竞争用乐观锁（`@Version`）；防重复用唯一约束；只有争用高且正确性确实需要时才用悲观锁（`@Lock(PESSIMISTIC_WRITE)`）。

```java
@Service
class OrderService {
    private final OrderRepository orders;
    private final ApplicationEventPublisher events;

    OrderService(OrderRepository orders, ApplicationEventPublisher events) {
        this.orders = orders;
        this.events = events;
    }

    @Transactional
    public OrderId place(PlaceOrder cmd) {
        // 唯一约束 (idempotency_key) 由数据库保证重复请求不会落两单
        Order order = orders.save(Order.from(cmd));
        events.publishEvent(new OrderPlaced(order.id())); // 提交后才由监听器处理
        return order.id();
    }
}

@Component
class OrderPlacedListener {
    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    void on(OrderPlaced event) { /* 发消息、调外部系统：此时数据已提交 */ }
}
```

## Spring 专项检查

- `@Transactional` 是否在被代理的 public 入口方法上；同类内部自调用会绕过事务。
- 回滚规则：默认只有非受检异常回滚，受检异常不回滚；需要时写 `rollbackFor`。
- `readOnly = true` 只用于真正只读的路径。
- 想用 `REQUIRES_NEW` 时先问：是在隔离审计日志，还是在掩盖回滚行为或更大的设计问题？
- `NESTED` 依赖数据库和平台（保存点），不是万能退路。

## 容易漏的细节

- 防重复和并发控制是两回事：唯一约束挡住一类竞争，挡不住丢失更新或写偏斜。
- 很多完整性错误在 flush 或 commit 时才抛，不在改实体的那一行；测试和异常处理要按这个设计。
- `UnexpectedRollbackException` 通常意味着内层操作已把事务标成 rollback-only，外层却想返回成功。
- 同一隔离级别在 PostgreSQL、MySQL、SQL Server 上防住的异常现象不同。
- 死锁和序列化失败的重试放在精心选择的最外层；重试一个已经产生外部副作用的半截流程很危险。

## 要标出来的反模式

- 默认在控制器上加 `@Transactional`，或给每个服务方法都加。
- 一个事务里先写库再做慢 HTTP 调用。
- 在事务里吞掉异常，转成"成功"的流程。
- 提交前就发出不可撤回的副作用。
- 没有幂等就假设重试安全。
- 用更大的传播设置掩盖边界不清。
- 项目本来没用 2PC/XA 却建议引入。

## 输出

- 一致性目标：要守的业务不变量。
- 建议边界：主事务从哪开始到哪结束。
- 传播与隔离：只写起作用的设置和理由。
- 幂等与并发：重复处理、加锁、重试安全。
- 外部副作用：哪些放到事务外或走 outbox。
- 验证：证明回滚、重复处理、冲突行为的测试场景（用 Testcontainers 真库跑，见 [testcontainers-jdbc.md](testcontainers-jdbc.md)）。
