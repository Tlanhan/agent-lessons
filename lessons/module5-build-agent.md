# Module 5：构建简单 Agent

## 5.1 Agent 什么时候停下来？

Agent 的退出逻辑有三种情况，缺一不可：

```
1. 任务完成  ← 结果符合预期
2. 遇到障碍  ← 无法继续，需要人介入
3. 超出边界  ← 防止无限循环的安全限制（max_steps）
```

只处理"完成"的 Agent，遇到错误会死循环。三种退出条件都要显式写进去。

### 用户的理解（原话）
> "结果和预期一样？"

第一反应就命中了最核心的停止条件。

---

## 5.2 Agentic Loop 的完整结构

```
输入：用户的目标
        ↓
┌─────────────────────────────┐
│         执行循环             │
│                             │
│  思考：下一步做什么？         │
│    ↓                        │
│  行动：调用工具               │
│    ↓                        │
│  观察：结果是什么？           │
│    ↓                        │
│  判断：                      │
│    ├─ 完成了？ → 退出，返回结果│
│    ├─ 卡住了？ → 退出，告诉用户│
│    └─ 继续？  → 回到"思考"   │
└─────────────────────────────┘
```

用 Python 伪代码表示：

```python
def run_agent(goal, tools, max_steps=20):
    history = [goal]

    for step in range(max_steps):          # 边界：最多执行 20 步

        action = llm.think(history)        # 思考：下一步做什么

        if action.type == "finish":        # 完成：结果符合预期
            return action.result

        if action.type == "give_up":       # 障碍：无法继续
            return f"卡住了：{action.reason}"

        result = tools.execute(action)     # 行动：调用工具
        history.append((action, result))   # 观察：记录结果进记忆

    return "超出最大步数限制"              # 安全退出
```

---

## 5.3 History：Agent 的短期记忆

`history` 在循环里不断追加每一步的行动和结果。

**没有 history 会发生什么：**

```
步骤1：读 config.py → 找到数据库配置
步骤2：思考... "我需要读 config.py"  ← 又来一遍！
步骤3：思考... "我需要读 config.py"  ← 无限循环
```

**有了 history，每次思考的输入是：**

```
目标 + [步骤1的行动+结果] + [步骤2的行动+结果] + ...
```

LLM 看到完整上下文，才能判断"已经做过什么、还差什么"。

### 用户的理解（原话）
> "没有 history 的话，每次思考都是从零开始，不知道之前做过什么"

---

## 5.4 History 增长的工程挑战

```
history 越长 → 占用上下文越多 → 成本越高、速度越慢
                              → 超出上下文窗口就崩溃
```

真实 Agent 框架的解决方案：**history 压缩**——把早期步骤摘要化，只保留关键信息，丢掉细节。这是 Agent 工程里最常见的挑战之一。

---

## 5.5 Skill 在 Agentic Loop 里的位置

Skill 在 `llm.think()` 之前注入，作为工作说明书：

```python
action = llm.think(skill_instructions + history)
                        ↑
                   Skill 在这里注入
```

三者的完整关系：

```
Skill（说明书）
    ↓ 注入上下文
LLM 思考 → 输出 tool_use
    ↓
工具执行 → 结果进 history
    ↓
LLM 继续思考（下一轮循环）
```

Skill、Tool Use、Agentic Loop 不是三个独立概念，而是同一个系统的三个层次。

---

## 关键术语表

| 术语 | 解释 |
|------|------|
| Agentic Loop | Agent 的执行循环：思考→行动→观察→判断 |
| History | Agent 的短期记忆，记录每一步的行动和结果 |
| max_steps | 安全限制，防止 Agent 无限循环 |
| History 压缩 | 把早期步骤摘要化，防止上下文溢出 |
| give_up | Agent 判断无法继续时的主动退出 |

---

*上一课：[Module 4 - 工具调用原理](./module4-tool-use.md)*
*下一课：[Module 6 - Multi-Agent 系统](./module6-multi-agent.md)*
