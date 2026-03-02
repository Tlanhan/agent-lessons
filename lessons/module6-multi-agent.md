# Module 6：Multi-Agent 系统

## 6.1 为什么需要多个 Agent？

单个 Agent 处理"分析 50 个文件找安全漏洞"时的三个问题：

```
问题1：上下文爆炸  → 50 个文件全进 history，超出窗口
问题2：串行处理慢  → 文件1分析完才能分析文件2
问题3：职责混乱    → 又读文件又分析又生成报告，难以维护
```

Multi-Agent 的解法：

```
Orchestrator（指挥官）：只负责拆、分、合
  ├── Subagent A → 文件 1-17（独立上下文）
  ├── Subagent B → 文件 18-34（独立上下文）
  └── Subagent C → 文件 35-50（独立上下文）
```

### 用户的理解（原话）
> "每个 Agent 负责分析一部分文件，再汇总结果"

---

## 6.2 Orchestrator + Subagent 模式

Orchestrator 只做三件事：**拆解任务 → 并行派发 → 汇总结果**，自己不做业务逻辑。

三个优势：

| 问题 | 解决方式 |
|------|---------|
| 上下文爆炸 | 每个 Subagent 只看自己那份，Orchestrator 只看汇总结果 |
| 串行慢 | 并行启动，总时间 ≈ 最慢的那个 Subagent |
| 职责混乱 | Subagent 专注执行，Orchestrator 专注调度 |

---

## 6.3 底层还是 tool_use

Multi-Agent 没有新机制，本质是：

```python
# Orchestrator 一次输出多个 tool_use：
<tool_use> Agent(security-reviewer, diff) </tool_use>
<tool_use> Agent(performance-reviewer, diff) </tool_use>
<tool_use> Agent(style-checker, diff) </tool_use>
# 和并行读 5 个文件一模一样，只是调用的"工具"恰好是另一个 Agent
```

---

## 6.4 Skill vs Agent：本质区别

| | Skill | Agent |
|--|-------|-------|
| 本质 | 注入当前 Claude 的上下文 | 启动全新的 Claude 实例 |
| 记忆 | 共享父级 history | 自己独立的 history |
| 执行 | 同步，在当前循环内 | 可并行，独立循环 |
| 适合 | 扩展当前任务的行为 | 独立完成一个子任务 |

**一句话**：Skill 是给当前 Claude 的说明书，Agent 是派出去的独立员工。

---

## 6.5 自定义 Agent 的三条核心规则

**规则一：明确输入契约**
Agent 启动时上下文为空，所有信息必须在 prompt 里，不能依赖对话历史。
缺少必要参数时，返回 `ERROR: 缺少 xxx`，不要猜测。

**规则二：明确输出契约**
Orchestrator 要解析汇总，输出格式必须固定。
Subagent 集群的输出格式应该统一，Orchestrator 只需学一种解析方式。

**规则三：自包含，职责单一**
不依赖外部上下文，只做一件事，做完返回，不询问是否继续。

---

## 6.6 何时使用 Multi-Agent？

| 场景 | 用单 Agent | 用 Multi-Agent |
|------|-----------|---------------|
| 任务可拆分为独立子任务 | | ✓ |
| 子任务可并行 | | ✓ |
| 单 Agent 上下文会溢出 | | ✓ |
| 不同子任务需要不同专长 | | ✓ |
| 任务简单、步骤少 | ✓ | |
| 子任务强依赖、必须串行 | ✓ | |

---

## 6.7 动手成果：代码审查流水线

设计并实际运行了一个完整的 Multi-Agent 系统：

```
code-review-orchestrator
  ├── security-reviewer   → 发现：SQL注入(P0)、命令注入(P0)、路径穿越(P1)...
  ├── performance-reviewer → 发现：全表加载(P0)、N+1查询(P1)...
  └── style-checker       → 发现：魔法数字(P1)、无意义命名(P1)...
```

三个 Subagent 真实并行运行，各自返回结构化结果，Orchestrator 汇总为完整审查报告。

**设计亮点**：三个 Subagent 输入输出格式完全一致（接口统一，内容专化），
Orchestrator 只需要学一种调用方式就能驱动所有 Subagent。

### 动手成果文件
- `exercises/agents/todo-finder/AGENT.md` — 简单 Agent（单职责、固定输入输出）
- `exercises/agents/code-review-orchestrator/AGENT.md` — 指挥官
- `exercises/agents/security-reviewer/AGENT.md` — 安全专项
- `exercises/agents/performance-reviewer/AGENT.md` — 性能专项
- `exercises/agents/style-checker/AGENT.md` — 规范专项
- `exercises/agents/sample_code.py` — 含各类问题的测试代码

---

## 关键术语表

| 术语 | 解释 |
|------|------|
| Orchestrator | 指挥官 Agent，负责拆解任务、派发、汇总，自己不做业务 |
| Subagent | 被派发的专项 Agent，独立上下文，单一职责 |
| 输入契约 | Agent 声明自己需要接收什么，缺少则报错 |
| 输出契约 | Agent 声明自己返回什么格式，供 Orchestrator 解析 |
| 接口统一，内容专化 | Subagent 集群的最佳实践：格式一致，职责各异 |

---

*上一课：[Module 5 - 构建简单 Agent](./module5-build-agent.md)*
*下一课：[Module 7 - 综合实战项目](./module7-capstone.md)*
