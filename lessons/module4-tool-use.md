# Module 4：工具调用（Tool Use）原理

## 4.1 LLM 怎么"执行动作"？

LLM 本身只能输出文字，但工具调用是真实动作。两者如何连接？

**答案：LLM 输出特殊格式的文字，外部程序解析后执行。**

```
你说："帮我读一下 config.py"
            ↓
Claude 输出特殊格式文字：
┌─────────────────────────────────┐
│ <tool_use>                      │
│   name: "Read"                  │
│   parameters:                   │
│     file_path: "config.py"      │
│ </tool_use>                     │
└─────────────────────────────────┘
            ↓
Claude Code（外部程序）解析，真正读取文件
            ↓
把结果塞回给 Claude：
┌─────────────────────────────────┐
│ <tool_result>                   │
│   [config.py 的内容...]         │
│ </tool_result>                  │
└─────────────────────────────────┘
            ↓
Claude 读到结果，继续回答
```

**LLM 自始至终只做一件事：输出文字。** 驱动真实世界的是包裹它的那个程序。

### 用户的理解（原话）

> "LLM 输出特殊格式的文字，外部程序解析后执行"

在没有任何提示的情况下，第一次猜测就命中了核心原理。

---

## 4.2 工具定义协议

LLM 和外部程序之间的约定叫**工具定义（Tool Definition）**，描述工具的名字、用途、参数：

```json
{
  "name": "Read",
  "description": "读取本地文件内容",
  "parameters": {
    "file_path": {
      "type": "string",
      "description": "文件的绝对路径"
    }
  }
}
```

对话开始时，Claude 就拿到了所有工具的定义清单。它知道：
- 有哪些工具可以用
- 每个工具叫什么名字
- 每个工具需要什么参数

然后**由 Claude 自己决定**什么时候调用哪个工具。

---

## 4.3 并行工具调用

需要同时读 5 个文件时，不是串行等待，而是并行执行：

```
Claude 在一次回复里输出 5 个 tool_use 块：

  <tool_use> Read("a.py") </tool_use>
  <tool_use> Read("b.py") </tool_use>
  <tool_use> Read("c.py") </tool_use>
  <tool_use> Read("d.py") </tool_use>
  <tool_use> Read("e.py") </tool_use>
            ↓
Claude Code 看到 5 个调用，同时执行（并行）
            ↓
5 个结果一起返回给 Claude
Claude 一次性拿到所有内容，继续处理
```

等待时间 = max(5个文件读取时间)，而不是 sum。

**关键细节**：Read 工具每次只接受一个文件路径，"批量"是通过一次输出多个 tool_use 块实现的，不是把多个路径塞进一个参数。

### 用户的理解与纠正

> 用户猜测："一次，因为可以将5个文件都塞入到tool_use中作为参数"

方向正确（一次、并行等待），机制细节有偏差：
不是一个 tool_use 带多个路径参数，而是一次输出多个独立的 tool_use 块。

---

## 4.4 Agent 工具：工具调用工具

Claude Code 有一个特殊工具叫 `Agent`，它和其他工具的区别：

```
普通工具调用：  Claude → Read/Grep/Bash → 返回数据
                                              ↑ 数据

Agent 工具调用： Claude → 启动新的 Claude 实例
                          新实例有自己的工具和循环
                          完成后返回结果
                                              ↑ 结果
```

这就是 Multi-Agent 的底层机制——本质上仍然是 tool_use，只不过调用的"工具"恰好是另一个 Agent。（详见 Module 6）

---

## 4.5 连接回 Skill

现在可以解释 Skill 的完整工作链：

```
SKILL.md 正文（自然语言）
"用 Grep 工具搜索..."
        ↓
Claude 理解意图
        ↓
Claude 输出 <tool_use> Grep(...) </tool_use>
        ↓
Claude Code 真正执行搜索
        ↓
结果返回，Claude 继续处理
```

**Skill 是意图，tool_use 是执行，Claude 做中间的翻译。**

### 用户的理解（原话）

> "因为 Skill 里的指令最终会变成 Claude 输出的 tool_use 调用"

一句话把 Skill → LLM → tool_use → 执行的整条链说清楚了。

---

## 关键术语表

| 术语 | 解释 |
|------|------|
| tool_use | LLM 输出的特殊格式文字，表示"我要调用这个工具" |
| tool_result | 工具执行结果返回给 LLM 的内容 |
| 工具定义 | LLM 和外部程序之间的约定，描述工具名称和参数格式 |
| 并行工具调用 | 一次输出多个 tool_use，外部程序同时执行，等最慢的那个 |
| Agent 工具 | 调用另一个 Claude 实例的特殊工具，Multi-Agent 的基础 |

---

*上一课：[Module 3 - 写第一个 Skill](./module3-first-skill.md)*
*下一课：[Module 5 - 构建简单 Agent](./module5-build-agent.md)*
