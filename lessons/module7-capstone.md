# Module 7：综合实战项目

## 7.1 实战场景：Vue 屎山代码原子化与重构

**真实需求**：对一个遗留 Vue 项目进行组件原子化、规范化，以及整体重构。
**核心痛点**：重构时不知道"规范"是什么，没有方向。

**解题思路**：规范不存在，就先生成规范；方向不清晰，就先摸清现状。

```
错误做法：凭感觉开始改代码
正确做法：摸底 → 定标准 → 按计划执行
```

---

## 7.2 系统架构：三 Skill + 一 Agent

```
/codebase-scan    → 产出 codebase-scan-report.md（数据）
       ↓
/standards-gen    → 读报告 → 产出 COMPONENT-STANDARDS.md（标准）
       ↓
/refactor-plan    → 读报告 + 读标准 → 产出 REFACTOR-PLAN.md（计划）
       ↓
component-atomizer → 针对具体组件，读标准 → 产出拆分方案（执行参考）
```

每个工具依赖前一步的产出文件，**强制按顺序思考**——这本身就是对付屎山的方法论。

### 文件结构

```
项目根目录/.claude/
├── skills/
│   ├── codebase-scan/SKILL.md    ← 扫描项目现状
│   ├── standards-gen/SKILL.md    ← 生成组件规范
│   └── refactor-plan/SKILL.md    ← 生成重构路线图
└── agents/
    └── component-atomizer/AGENT.md ← 拆分单个组件
```

---

## 7.3 Vue 屎山的典型特征

| 特征 | 对应解法 |
|------|---------|
| 巨型 .vue 文件（500+ 行） | component-atomizer 拆分 |
| 逻辑全堆在 Options API | 迁移到 Composition API + script setup |
| axios 直接写在组件里 | 提取到 src/api/ |
| 相同逻辑散落各处 | 提取为 composable |
| 组件层级混乱 | 按 atom/molecule/organism/page 四层重建 |

### Vue 组件四层分类标准

```
atoms/      无业务逻辑，纯 UI，可跨项目复用
            判断：没有 API 调用，没有 store 引用
            例：Button、Input、Tag

molecules/  由原子组合，有简单交互，无 API 调用
            例：SearchBar、FormField

organisms/  承载业务逻辑，可调用 API 或 store
            例：UserForm、OrderList

pages/      只做布局组合，逻辑下沉到 organisms 和 composables
```

---

## 7.4 Agent 迭代的核心思路

> 这是 Agent 开发中最重要的能力，也是和写普通代码最不一样的地方。

**核心认知**：Agent 出问题时，问题一定出在 AGENT.md 里的某一条指令上。
迭代 = 找到那条指令，修得更精确。

### 四种典型问题与修法

---

**问题一：Claude 做了不该做的事**

症状示例：`component-atomizer` 不只给方案，还顺手修改了代码。

```
根因：约束写得不够强
修法：在"约束"部分加反例，直接点名禁止的工具
```

```markdown
## 约束
- ❌ 不要输出修改后的完整代码
- ❌ 不要使用 Edit/Write 工具
```

---

**问题二：Claude 跳过了某个步骤**

症状示例：扫描时跳过了重复逻辑识别，直接输出报告。

```
根因：指令有了，但没说"为什么重要"
修法：在该步骤旁加原因说明
```

```markdown
### 第三步：识别重复逻辑
> 不要跳过这步。重复逻辑是提取 composable 的最直接依据，
> 没有这份数据，后续的 /standards-gen 无法判断要提取什么。
```

---

**问题三：输出格式不稳定**

症状示例：有时输出表格，有时输出纯文字，格式飘忽。

```
根因：只描述了格式，没给具体示例
修法：在输出契约里加一个填充了真实内容的示例（few-shot）
```

```markdown
## 输出契约

格式示例（严格按此输出，包括空行和缩进）：

### 当前状况
- 总行数：487 行（template: 180, script: 287, style: 20）
- 主要问题：
  1. API 调用直接写在 script 中
  2. 列表渲染内容超过 30 行
```

---

**问题四：对某类情况判断总是出错**

症状示例：把所有超过 200 行的组件都标为"超大"，但大型表单是合理的。

```
根因：规则太绝对，没有考虑例外情况
修法：把绝对规则改为"条件 + 例外"
```

```markdown
script > 300 行 且 满足以下任一条件，才标记为超大：
- 包含 2 种以上不相关的业务逻辑

以下情况不标记，即使行数超过 300：
- 纯粹的大型表单组件（字段多但逻辑统一）
```

---

### 迭代的三步操作流程

```
1. 记录症状（具体说清楚什么情况下出了什么问题）
       ↓
2. 定位到 AGENT.md 的具体位置（哪一节的哪一条指令）
       ↓
3. 针对性修改，只改这一处，然后测试
```

**最重要的纪律**：每次只改一处。改多了不知道是哪条起了作用，下次遇到同样问题还是不会改。

---

### 在 AGENT.md 末尾维护迭代记录

```markdown
## 迭代记录

### 2026-03-02
- 问题：经常跳过重复逻辑扫描步骤
- 修改：在第三步加了"不要跳过"的原因说明

### 2026-03-05
- 问题：composable 骨架总是不完整
- 修改：在输出契约里加了带 return 的完整示例
```

这个记录是**给下次改动的自己看的**——你会知道这条规则是为了解决什么问题而加的，不会在下次迭代时把它误删。

---

## 7.5 全课程知识连接

从 Module 1 到 Module 7，所有概念最终汇聚在这个实战系统里：

| 概念 | 在实战系统中的体现 |
|------|-----------------|
| Agentic Loop | component-atomizer 读文件→分析→输出方案的循环 |
| Tool Use | Glob 找文件、Grep 搜模式、Read 读内容、Write 写报告 |
| Skill | codebase-scan、standards-gen、refactor-plan |
| Agent | component-atomizer（独立实例，自包含） |
| 输入/输出契约 | 每个工具严格声明接收什么、返回什么 |
| 阶段间数据传递 | 报告文件作为 Skill 之间的"接力棒" |
| 迭代方法论 | 四类问题 + 三步修法 + 迭代记录 |

---

## 动手成果

- `exercises/vue-refactor-system/.claude/skills/codebase-scan/SKILL.md`
- `exercises/vue-refactor-system/.claude/skills/standards-gen/SKILL.md`
- `exercises/vue-refactor-system/.claude/skills/refactor-plan/SKILL.md`
- `exercises/vue-refactor-system/.claude/agents/component-atomizer/AGENT.md`

**使用方式**：将 `.claude/` 目录复制到 Vue 项目根目录，在该项目中打开 Claude Code 即可使用。

---

*上一课：[Module 6 - Multi-Agent 系统](./module6-multi-agent.md)*
