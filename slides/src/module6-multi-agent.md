---
marp: true
theme: agent-course
paginate: true
---

<!-- _class: title-slide -->

# Module 6：Multi-Agent 系统

---

## 6.1 为什么需要多个 Agent？

单个 Agent 的三个问题：

```
问题1：上下文爆炸  → 50 个文件全进 history，超出窗口
问题2：串行处理慢  → 文件1分析完才能分析文件2
问题3：职责混乱    → 又读文件又分析又生成报告
```

> **用户的理解**："每个 Agent 负责分析一部分文件，再汇总结果"

---

## 6.2 Orchestrator + Subagent 模式

```
Orchestrator（指挥官）：只负责拆、分、合
  ├── Subagent A → 文件 1-17（独立上下文）
  ├── Subagent B → 文件 18-34（独立上下文）
  └── Subagent C → 文件 35-50（独立上下文）
```

| 问题 | 解决方式 |
|------|---------|
| 上下文爆炸 | 每个 Subagent 只看自己那份 |
| 串行慢 | 并行启动，总时间 ≈ 最慢的那个 |
| 职责混乱 | Subagent 专注执行，Orchestrator 专注调度 |

---

## 6.3 底层还是 tool_use

```python
# Orchestrator 一次输出多个 tool_use：
<tool_use> Agent(security-reviewer, diff) </tool_use>
<tool_use> Agent(performance-reviewer, diff) </tool_use>
<tool_use> Agent(style-checker, diff) </tool_use>
# 和并行读 5 个文件一模一样
```

---

## 6.4 Skill vs Agent

| | Skill | Agent |
|--|-------|-------|
| 本质 | 注入当前 Claude 的上下文 | 启动全新的 Claude 实例 |
| 记忆 | 共享父级 history | 自己独立的 history |
| 执行 | 同步，在当前循环内 | 可并行，独立循环 |
| 适合 | 扩展当前任务的行为 | 独立完成一个子任务 |

**一句话**：Skill 是给当前 Claude 的说明书，Agent 是派出去的独立员工。

---

## 6.5 自定义 Agent 三条核心规则

**规则一：明确输入契约**
Agent 启动时上下文为空，所有信息必须在 prompt 里。
缺少参数 → 返回 `ERROR: 缺少 xxx`，不要猜测。

**规则二：明确输出契约**
Orchestrator 要解析汇总，输出格式必须固定。
Subagent 集群：**接口统一，内容专化**。

**规则三：自包含，职责单一**
只做一件事，做完返回，不询问是否继续。
