---
marp: true
theme: agent-course
paginate: true
---

<!-- _class: title-slide -->

# Module 5：构建简单 Agent

---

## 5.1 Agent 什么时候停下来？

三种退出条件，缺一不可：

```
1. 任务完成  ← 结果符合预期
2. 遇到障碍  ← 无法继续，需要人介入
3. 超出边界  ← 防止无限循环（max_steps）
```

只处理"完成"的 Agent，遇到错误会死循环。

> **用户的理解**："结果和预期一样？"

---

## 5.2 Agentic Loop 完整结构

```python
def run_agent(goal, tools, max_steps=20):
    history = [goal]

    for step in range(max_steps):        # 边界：最多 20 步

        action = llm.think(history)      # 思考

        if action.type == "finish":      # 完成
            return action.result

        if action.type == "give_up":     # 障碍
            return f"卡住了：{action.reason}"

        result = tools.execute(action)   # 行动
        history.append((action, result)) # 观察

    return "超出最大步数限制"            # 安全退出
```

---

## 5.3 History：Agent 的短期记忆

**没有 history**：
```
步骤1：读 config.py → 找到配置
步骤2：思考... "我需要读 config.py"  ← 又来一遍！
步骤3：思考... "我需要读 config.py"  ← 无限循环
```

**有了 history**，每次思考输入是：
```
目标 + [步骤1行动+结果] + [步骤2行动+结果] + ...
```

> **用户的理解**："没有 history 的话，每次思考都是从零开始，不知道之前做过什么"

---

## 5.4 History 的工程挑战

```
history 越长 → 占用上下文越多 → 成本高、速度慢
                              → 超出上下文窗口就崩溃
```

真实解决方案：**history 压缩**
把早期步骤摘要化，只保留关键信息。

---

## 5.5 Skill 在 Agentic Loop 里的位置

```python
action = llm.think(skill_instructions + history)
                        ↑
                   Skill 在这里注入
```

**三者的完整关系**：

```
Skill（说明书）注入上下文
    ↓
LLM 思考 → 输出 tool_use
    ↓
工具执行 → 结果进 history
    ↓
LLM 继续思考（下一轮循环）
```
