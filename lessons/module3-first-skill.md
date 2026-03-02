# Module 3：写第一个 Skill

## 3.1 Skill 的三个复杂度层次

写 Skill 不是非此即彼，而是按需选择复杂度：

```
简单 Skill          中等 Skill              复杂 Skill
──────────          ──────────────          ──────────────────────
单文件               多阶段执行               主文件 + references/
单一任务             条件分支                 多工具协同
固定流程             阶段间传递结果            子文件构成知识库
```

**原则**：从最简单的开始，够用就行，不要过度设计。

---

## 3.2 第一个 Skill：secret-scanner

目标：扫描代码中硬编码的密码、密钥、token。

关键设计决策：

**排除规则和识别规则同样重要**

```markdown
## 要找什么

### 高危模式（必须报告）
- password = "xxx"
- api_key = "xxx"

### 排除规则（有这些就不报告）
- 值是占位符：password = "your_password_here"
- 值是环境变量：password = os.environ["PASSWORD"]
```

只写"找什么"而不写"什么情况跳过"，Claude 会产生大量误报。
**好的 Skill = 识别规则 + 排除规则，缺一不可。**

---

## 3.3 复杂 Skill：doc-generator

这个案例展示了三个进阶机制：

### 机制一：references/ 子文件

```
skills/doc-generator/
├── SKILL.md                      ← 主文件（指挥官）
└── references/
    ├── doc-templates.md          ← 文档模板库
    ├── style-guide.md            ← 写作风格规范
    └── language-patterns.md      ← 语言识别规则
```

主文件在"第零步"声明：先 Read 这三个文件，再开始工作。
Claude 读完所有文件后，三份内容共同构成它的"知识库"。

> 注意上下文成本：references/ 文件越大，占用上下文窗口越多。只放必要内容。

### 机制二：条件分支

```markdown
### 路径 A：生成 README    → 用 Write 工具写入 README.md
### 路径 B：生成 API 文档  → 用 Write 工具写入 docs/api.md
### 路径 C：补充 inline 注释 → 用 Edit 工具修改原文件
```

同一个 Skill，根据用户意图走不同路径，调用不同工具。

### 机制三：阶段间数据传递

```
第二步：分析代码 → 在"脑中"维护公共函数清单
    ↓
第三步：生成文档 → 直接使用这份清单
```

前一阶段的输出 = 后一阶段的输入。这是多阶段 Skill 的核心逻辑。

---

## 3.4 项目级 Skill：module-logger

**全局 vs 项目级 Skill**

```
~/.claude/skills/          ← 全局：所有项目都能用
项目根目录/.claude/skills/ ← 项目级：只在这个项目生效
```

module-logger 放在本项目的 `.claude/skills/` 下，其他项目看不到它。

---

## 3.5 写给 Claude 的"说服文字"

Skill 正文里所有文字 Claude 都会读，包括注释。这是设计 Skill 的核心认知：

| 写法 | 效果 |
|------|------|
| 只写"先读这三个文件" | Claude 可能在简单任务时跳过 |
| 写"先读...，**原因**：不读就开始写，输出会不一致" | Claude 理解重要性，不会跳过 |
| `❌ 这个函数用于...` vs `✅ 解析 JWT token` | 纠正 Claude 的默认倾向 |

### 用户的理解（原话）

> "是给 Claude 看的"

这句话说明理解了 Skill 的本质：**SKILL.md 不是给人看的文档，是和 Claude 的对话。**

写 Skill = 用自然语言说服 Claude 按你的方式做事。

---

## 关键术语表

| 术语 | 解释 |
|------|------|
| references/ | Skill 的知识库子目录，主文件显式声明后 Claude 会 Read 进来 |
| 排除规则 | 告诉 Claude 什么情况下不触发，减少误报 |
| 阶段间数据传递 | 前一步的输出直接作为后一步的输入 |
| 项目级 Skill | 放在项目 `.claude/skills/` 下，只对当前项目生效 |

---

*上一课：[Module 2 - 什么是 Skill？](./module2-what-is-skill.md)*
*下一课：[Module 4 - 工具调用原理](./module4-tool-use.md)*
