# 02 · Skill 创建工作流

> WorkBuddy/Claude Code Skill 的创建、优化、测试 SOP。基于内置 `skill-creator`。

## 何时启用

- 用户说"创建 / 写一个 / 新建 / 优化 skill"
- 反复重写的同类工作（值得抽成 skill）
- 跨项目复用的领域知识

## 5 步流程

### Step 1：理解需求 — 用 3 个具体例子倒推

问自己/问用户：
- 用户会说什么话触发这个 skill？（"帮我做 X"）
- 想象 3 个真实使用场景
- 每个场景需要的输入、输出、约束是什么？

### Step 2：规划资源 — 把重复部分抽出来

| 资源类型 | 用途 | 何时用 |
|---------|------|--------|
| `scripts/` | 可执行代码 | 同一段代码反复写、需要确定性 |
| `references/` | 文档（按需加载） | 大文档、schema、API 参考 |
| `assets/` | 输出素材 | 模板/Logo/boilerplate |

### Step 3：初始化

```bash
python "D:/Program Files/WorkBuddy/resources/app.asar.unpacked/resources/builtin-skills/skill-creator/scripts/init_skill.py" <skill-name>
# 默认装到 ~/.workbuddy/skills/<skill-name>/
# 项目级：加 --path "D:/WorkBuddy/<项目>/.workbuddy/skills/"
```

### Step 4：编写 SKILL.md

**强制要求**：
- YAML frontmatter 必须有 `name` + `description`
- description 用第三人称："This skill should be used when..."
- 标注 `agent_created: true`（让 `skill_manage` 能改）
- 正文用**祈使句**（动词开头），不用第二人称

**结构选型**（挑一个或混搭）：
1. **Workflow-Based**（流程型）— 步骤明确时
2. **Task-Based**（任务型）— 工具集合
3. **Reference**（参考型）— 标准/规范
4. **Capabilities-Based**（能力型）— 集成系统

### Step 5：验证 + 打包

```bash
# 验证
python "D:/Program Files/WorkBuddy/resources/app.asar.unpacked/resources/builtin-skills/skill-creator/scripts/quick_validate.py" ~/.workbuddy/skills/<skill-name>

# 打包（可选）
python "D:/Program Files/WorkBuddy/resources/app.asar.unpacked/resources/builtin-skills/skill-creator/scripts/package_skill.py" ~/.workbuddy/skills/<skill-name> ./dist
```

## 安装前安全审计（铁律）

安装**从外部来源**（marketplace / 第三方仓库）来的 skill 前，**必须**先调内置 `skills-security-check` 跑一遍安全审计。审计通过才能装。

## 反模式

| ❌ 一上来就开 100kb 长文档 | ✅ SKILL.md 控制在 5k 字内，详细放 references/ |
| ❌ SKILL.md + references 重复同一段 | ✅ 互斥原则：要么在 SKILL.md，要么在 references |
| ❌ 装完不测试 | ✅ 装完跑一个真实任务验证 |
