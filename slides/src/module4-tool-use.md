---
marp: true
theme: agent-course
paginate: true
---

<!-- _class: title-slide -->

# Module 4：工具调用（Tool Use）原理

---

## 4.1 LLM 怎么"执行动作"？

**答案：LLM 输出特殊格式的文字，外部程序解析后执行。**

```
你说："帮我读一下 config.py"
            ↓
Claude 输出：
  <tool_use>
    name: "Read"
    parameters: { file_path: "config.py" }
  </tool_use>
            ↓
Claude Code 解析，真正读取文件
            ↓
结果塞回给 Claude，Claude 继续回答
```

> **用户的理解**："LLM 输出特殊格式的文字，外部程序解析后执行"

---

## 4.2 工具定义协议

LLM 在对话开始时就拿到所有工具的定义清单：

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

**由 Claude 自己决定**什么时候调用哪个工具。

---

## 4.3 并行工具调用

```
Claude 一次输出 5 个 tool_use 块：

  <tool_use> Read("a.py") </tool_use>
  <tool_use> Read("b.py") </tool_use>
  <tool_use> Read("c.py") </tool_use>
  <tool_use> Read("d.py") </tool_use>
  <tool_use> Read("e.py") </tool_use>
            ↓
Claude Code 同时执行（并行）
            ↓
5 个结果一起返回
```

等待时间 = **max**（5个文件读取时间），而不是 sum。

---

## 4.4 Agent 工具：工具调用工具

```
普通工具：  Claude → Read/Grep/Bash → 返回数据

Agent工具：  Claude → 启动新的 Claude 实例
                      新实例有自己的工具和循环
                      完成后返回结果
```

这就是 Multi-Agent 的底层机制——本质仍然是 tool_use。

---

## 4.5 Skill 的完整工作链

```
SKILL.md 正文（自然语言）
"用 Grep 工具搜索..."
        ↓
Claude 理解意图
        ↓
Claude 输出 <tool_use> Grep(...) </tool_use>
        ↓
Claude Code 真正执行搜索
```

**Skill 是意图，tool_use 是执行，Claude 做中间的翻译。**

> **用户的理解**："Skill 里的指令最终会变成 Claude 输出的 tool_use 调用"
