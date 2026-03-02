# AI Agent & Skill 学习计划

> 目标：从零开始，掌握 AI Agent 和 Skill 的核心概念，并能自己动手编写。

---

## 全局路线图

```
概念理解 → Skill 入门 → Tool Use 原理 → Agent 构建 → Multi-Agent → 实战项目
```

---

## Module 1：什么是 AI Agent？
**目标**：建立正确的心智模型
- 1.1 LLM 是什么，它能做什么，不能做什么
- 1.2 Agent = LLM + 工具 + 循环
- 1.3 ReAct 模式（思考 → 行动 → 观察）
- 1.4 实例观察：Claude Code 本身就是一个 Agent

**交付物**：能用自己的话解释什么是 Agent

---

## Module 2：什么是 Skill？
**目标**：理解 Claude Code 中的 Skill 机制
- 2.1 Skill 的本质：带名字的提示词（Prompt）
- 2.2 Skill 的调用方式：`/skill-name`
- 2.3 现有 Skill 解剖：读懂一个真实 Skill
- 2.4 Skill 与普通对话的区别

**交付物**：能读懂任意一个 Skill 文件

---

## Module 3：写第一个 Skill
**目标**：动手创建并调用自己的 Skill
- 3.1 Skill 文件结构
- 3.2 写一个"代码总结" Skill
- 3.3 测试和迭代
- 3.4 Skill 的最佳实践

**交付物**：一个可运行的自定义 Skill

---

## Module 4：工具调用（Tool Use）原理
**目标**：理解 LLM 如何与外部世界交互
- 4.1 为什么需要工具
- 4.2 工具调用的完整流程
- 4.3 Claude 的工具清单（Bash, Read, Write, Grep...）
- 4.4 用 Python 实现一个最简单的工具调用

**交付物**：一个带工具调用的最小 Agent 示例

---

## Module 5：构建简单 Agent
**目标**：从头构建一个可运行的 Agent
- 5.1 Agent 的基本框架
- 5.2 循环执行（agentic loop）
- 5.3 状态管理
- 5.4 错误处理和退���条件

**交付物**：一个可以自主完成任务的简单 Agent

---

## Module 6：Multi-Agent 系统
**目标**：理解多个 Agent 协作的架构
- 6.1 为什么需要多个 Agent
- 6.2 Orchestrator + Subagent 模式
- 6.3 Claude Code 中的多 Agent（Explore、Plan 等）
- 6.4 你的协作环境：Claude + Codex + Gemini

**交付物**：设计一个多 Agent 协作方案

---

## Module 7：综合实战项目
**目标**：独立完成一个有价值的 Agent/Skill 项目
- 由你选择一个真实需求
- 运用前面所有知识
- 完整交付：设计 → 实现 → 测试 → 文档

---

## 学习规则
1. **每个 Module 先理解再动手** — 不跳步
2. **每次学习后更新进度** — 保持记录
3. **遇到问题立刻问** — 不积压困惑
4. **学了就用** — 在真实场景中练习

---

*当前状态：初始化完成，准备开始 Module 1*
