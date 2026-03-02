---
marp: true
theme: agent-course
paginate: true
---

<!-- _class: title-slide -->

# AI Agent & Skill
## 从零到实战完整课程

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

---

<!-- _class: title-slide -->

# Module 2：什么是 Skill？

---

## 2.1 Skill 的本质

Skill 是一段**有名字的提示词（Prompt）**，通过 `/skill-name` 触发。

```
/commit  →  展开为一段精心设计的提示词  →  Claude 按这个提示词执行
```

你可以把 Skill 理解为：**给 Claude 的工作说明书**。

---

## 2.2 为什么需要 Skill？

**没有 Skill 时**：
```
你每次都要说："帮我写一个规范的 git commit，要用 conventional commit 格式，
中英文都要有，要分析改动内容..."
```

**有了 /commit Skill**：
```
你只需要说：/commit
```

Skill 的价值：
- 把重复的指令封装起来
- 保持输出质量的一致性
- 降低使用门槛

---

## 2.3 Skill 文件结构

```
~/.claude/skills/          ← 全局：所有项目都能用
项目根目录/.claude/skills/ ← 项目级：只在这个项目生效
```

每个 Skill 是一个 Markdown 文件：

```markdown
---
name: "skill-name"
description: "触发条件描述"
---

# 正文：给 Claude 的工作说明书
```

---

## 2.4 两种触发方式

| 类型 | 触发方式 | 谁决定用 |
|------|---------|---------|
| 用户调用型 | `/commit`、`/simplify` | 你主动输入 |
| 自动识别型 | 说"帮我审查代码"，Claude 自动判断 | Claude 匹配 description |

---

## 2.5 Skill 和 Agent 的关系

```
Skill ──触发──→ Claude（LLM）──使用──→ 工具（Bash/Read/Write...）
                    ↑
              这个整体 = Agent
```

Skill 是 **给 Agent 的任务说明**。

> **核心认知**：SKILL.md 不是给人看的文档，是和 Claude 的对话。
> 写 Skill = 用自然语言说服 Claude 按你的方式做事。

---

<!-- _class: title-slide -->

# Module 3：写第一个 Skill

---

## 3.1 Skill 的三个复杂度层次

```
简单 Skill          中等 Skill              复杂 Skill
──────────          ──────────────          ──────────────────────
单文件               多阶段执行               主文件 + references/
单一任务             条件分支                 多工具协同
固定流程             阶段间传递结果            子文件构成知识库
```

**原则**：从最简单的开始，够用就行，不要过度设计。

---

## 3.2 关键设计决策：排除规则

只写"找什么"而不写"什么情况跳过"，Claude 会产生大量误报。

```markdown
### 高危模式（必须报告）
- password = "xxx"
- api_key = "xxx"

### 排除规则（有这些就不报告）
- 值是占位符：password = "your_password_here"
- 值是环境变量：password = os.environ["PASSWORD"]
```

**好的 Skill = 识别规则 + 排除规则，缺一不可。**

---

## 3.3 复杂 Skill：references/ 机制

```
skills/doc-generator/
├── SKILL.md                      ← 主文件（指挥官）
└── references/
    ├── doc-templates.md          ← 文档模板库
    ├── style-guide.md            ← 写作风格规范
    └── language-patterns.md      ← 语言识别规则
```

主文件在"第零步"声明：先 Read 这三个文件，再开始工作。

> 注意：references/ 文件越大，占用上下文窗口越多。只放必要内容。

---

## 3.4 条件分支 + 阶段间数据传递

```markdown
### 路径 A：生成 README    → 用 Write 工具
### 路径 B：生成 API 文档  → 用 Write 工具
### 路径 C：补充 inline 注释 → 用 Edit 工具
```

**阶段间数据传递**：
```
第二步：分析代码 → 在"脑中"维护公共函数清单
    ↓
第三步：生成文档 → 直接使用这份清单
```

前一阶段的输出 = 后一阶段的输入。

---

## 3.5 写给 Claude 的"说服文字"

| 写法 | 效果 |
|------|------|
| 只写"先读这三个文件" | Claude 可能在简单任务时跳过 |
| 写"先读...，**原因**：不读就不一致" | Claude 理解重要性，不会跳过 |
| `❌ 这个函数用于...` vs `✅ 解析 JWT token` | 纠正 Claude 的默认倾向 |

> **用户的理解**："是给 Claude 看的"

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

---

<!-- _class: title-slide -->

# Module 7：综合实战 + Agent 迭代方法论

---

## 7.1 实战场景

**需求**：Vue 屎山项目的原子化与重构
**核心痛点**：不知道"规范"是什么，无从下手

**解题思路**：
```
错误做法：凭感觉开始改代码

正确做法：摸底 → 定标准 → 按计划执行
```

---

## 7.2 系统架构

```
/codebase-scan    → 产出 codebase-scan-report.md
       ↓
/standards-gen    → 产出 COMPONENT-STANDARDS.md
       ↓
/refactor-plan    → 产出 REFACTOR-PLAN.md
       ↓
component-atomizer → 针对具体组件输出拆分方案
```

每个工具依赖前一步的产出——**强制按顺序思考**。

---

## 7.3 Agent 迭代的核心思路

> **核心认知**：Agent 出问题时，问题一定出在 AGENT.md 里的某一条指令上。
> 迭代 = 找到那条指令，修得更精确。

---

## 问题一：做了不该做的事

```
根因：约束写得不够强
修法：加反例，直接点名禁止的工具
```
```markdown
❌ 不要输出修改后的完整代码
❌ 不要使用 Edit/Write 工具
```

## 问题二：跳过了某个步骤

```
根因：指令有了，但没说"为什么重要"
修法：在该步骤旁加原因说明
```

---

## 问题三：输出格式不稳定

```
根因：只描述格式，没给具体示例
修法：加一个填充了真实内容的示例（few-shot）
```

## 问题四：对某类情况判断出错

```
根因：规则太绝对，没有考虑例外情况
修法：把绝对规则改为"条件 + 例外"
```

---

## 迭代三步流程

```
1. 记录症状
   具体说清楚：什么情况下，出了什么问题
       ↓
2. 定位到 AGENT.md 的具体位置
   哪一节，哪一条指令
       ↓
3. 针对性修改，只改这一处，然后测试
```

**最重要的纪律**：每次只改一处。

---

## 在 AGENT.md 末尾维护迭代记录

```markdown
## 迭代记录

### 2026-03-02
- 问题：经常跳过重复逻辑扫描步骤
- 修改：在第三步加了"不要跳过"的原因说明

### 2026-03-05
- 问题：composable 骨架总是不完整
- 修改：在输出契约里加了带 return 的完整示例
```

这个记录是**给下次改动的自己看的**。

---

## 全课程知识连接

| 概念 | 在实战系统中的体现 |
|------|-----------------|
| Agentic Loop | component-atomizer 的执行循环 |
| Tool Use | Glob/Grep/Read/Write 组合使用 |
| Skill | codebase-scan、standards-gen、refactor-plan |
| Agent | component-atomizer（独立实例） |
| 输入/输出契约 | 每个工具严格声明接收和返回 |
| 阶段间数据传递 | 报告文件作为 Skill 之间的"接力棒" |
| 迭代方法论 | 四类问题 + 三步修法 + 迭代记录 |

---
