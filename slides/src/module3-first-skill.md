---
marp: true
theme: agent-course
paginate: true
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
