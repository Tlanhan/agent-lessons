# Module 2：什么是 Skill？

## 2.1 Skill 的本质

Skill 是一段**有名字的提示词（Prompt）**，通过 `/skill-name` 触发。

本质上：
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

## 2.3 解剖一个真实的 Skill

看看 `/simplify` skill 是什么：

```markdown
# simplify skill

Review changed code for reuse, quality, and efficiency,
then fix any issues found.
```

就这么简单！一个 Skill 可以只有一两句话。

当你调用 `/simplify` 时：
1. Claude Code 把这段提示词注入对话
2. Claude 理解"要做什么"
3. Claude 开始执行（可能调用工具查看代码、然后修改）

---

## 2.4 Skill 文件在哪里？

Claude Code 的 Skill 存放位置：

```
~/.claude/skills/          ← 个人自定义 skill
项目根目录/.claude/skills/ ← 项目级 skill（未来学习）
```

Skill 文件格式：Markdown（.md 文件）

```
~/.claude/skills/
├── commit.md      ← /commit 对应的文件
├── simplify.md    ← /simplify 对应的文件
└── ...
```

---

## 2.5 Skill 和 Agent 的关系

```
Skill ──触发──→ Claude（LLM）──使用──→ 工具（Bash/Read/Write...）
                    ↑
              这个整体 = Agent
```

Skill 是 **给 Agent 的任务说明**，Agent 会利用自己的工具来完成 Skill 描述的工作。

---

## 练习 2：读懂一个 Skill

在下一步，我们会：
1. 找到你系统中已有的 Skill 文件
2. 一起读懂它的结构
3. 预测它会让 Claude 做什么

---

*上一课：[Module 1 - 什么是 AI Agent？](./module1-what-is-agent.md)*
*下一课：[Module 3 - 写第一个 Skill](./module3-first-skill.md)*
