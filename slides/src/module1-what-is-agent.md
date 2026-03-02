---
marp: true
theme: agent-course
paginate: true
---

<!-- _class: title-slide -->

# Module 1：什么是 AI Agent？

---

## 1.1 先从 LLM 说起

**LLM（大语言模型）** 本质上是一个"文字接龙高手"：
- 输入：一段文字（Prompt）
- 输出：接下来最可能的文字

它很聪明，但有一个根本限制：**它只能生成文字，不能执行动作。**

```
用户："帮我查一下今天的天气"
LLM："好的，今天的天气是..." ← 这是捏造的！它根本没法上网查！
```

---

## 1.2 Agent 解决了什么问题？

**Agent = LLM + 工具 + 执行循环**

给 LLM 配备真实的工具（Tool），让它可以：
- 搜索网络
- 读写文件
- 执行代码
- 调用 API

```
Agent：
  1. [思考] 我需要调用天气 API
  2. [行动] 调用 get_weather(city="北京")
  3. [观察] 返回 {"temp": 18, "weather": "晴"}
  4. [回答] "今天北京天气晴，18度"
```

这就是真正的 Agent：**能感知、能决策、能行动**。

---

## 1.3 ReAct 模式

ReAct = **Re**asoning + **Act**ing（推理 + 行动）

```
┌─────────────────────────────────────┐
│              ReAct 循环              │
│                                     │
│  Thought（我需要做什么）             │
│      ↓                              │
│  Action（调用工具）                  │
│      ↓                              │
│  Observation（工具返回结果）         │
│      ↓                              │
│  Thought（分析结果，决定下一步）      │
│      ↓                              │
│  ... 循环直到任务完成 ...             │
│      ↓                              │
│  Final Answer（给用户最终回答）      │
└─────────────────────────────────────┘
```

---

## 1.4 你每天都在用的 Agent：Claude Code

| Agent 组件 | Claude Code 中的实现 |
|-----------|-------------------|
| LLM | Claude 模型 |
| 工具 | Read, Write, Bash, Grep, Glob... |
| 执行循环 | 每次对话轮次 |
| 记忆 | 对话历史 + Memory 文件 |

---

## 关键术语表

| 术语 | 解释 |
|-----|------|
| LLM | 大语言模型，文字预测引擎 |
| Agent | 能使用工具、自主行动的 AI 系统 |
| Tool/工具 | Agent 可以调用的外部能力 |
| ReAct | 推理-行动循环，最常见的 Agent 模式 |
| Agentic Loop | Agent 不断循环执行直到任务完成 |
| Orchestrator | 指挥多个子 Agent 的主 Agent |
| Subagent | 被主 Agent 调用的专门 Agent |
