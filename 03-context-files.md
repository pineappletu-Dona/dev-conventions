# 03 · 项目上下文管理（Planning with Files · 自建版）

> 解决"Codex 容易丢上下文"的问题。需求/计划/决策全部写进 Markdown，磁盘即记忆。

## 核心思想

```
需求 → Markdown（项目根 docs/）
计划 → Markdown（每个 feature 一份 plan）
决策 → Markdown（ADR 架构决策记录）
上下文丢失？ → 重新读 docs/ 就回来
```

## 推荐目录结构

```
项目根/
├── docs/
│   ├── README.md                # 文档索引
│   ├── requirements/            # 需求文档
│   │   └── <feature>.md
│   ├── plans/                   # 实施计划
│   │   └── plan-<feature>.md
│   ├── decisions/               # 架构决策记录（ADR）
│   │   └── 0001-use-mariadb.md
│   ├── api/                     # 接口文档
│   ├── env/                     # 环境变量说明
│   └── deploy/                  # 部署文档
├── .workbuddy/
│   └── memory/                  # 日常记忆
│       ├── YYYY-MM-DD.md
│       └── MEMORY.md
```

## 每类文档的最小模板

### 需求（requirements/<feature>.md）

```markdown
# 需求：<feature>

## 目标
<1 句话>

## 用户故事
- 作为 <角色>，我希望 <动作>，以便 <价值>

## 验收标准
- [ ] <可测试条件 1>
- [ ] <可测试条件 2>

## 不做（Out of Scope）
- <明确排除>

## 风险
- <已知风险 + 应对>
```

### 计划（plans/plan-<feature>.md）

```markdown
# 计划：<feature>

## 涉及文件
- <文件 1> — <改动说明>
- <文件 2> — <改动说明>

## 步骤
1. <步骤 1>
2. <步骤 2>

## 验证
- 单元测试
- 集成测试
- 手动截图

## 不做
- <明确排除>
```

### 决策（decisions/000X-<title>.md）

```markdown
# ADR 000X：<决策标题>

## 状态
Accepted / Deprecated

## 背景
<为什么需要决策>

## 选项
1. 选项 A — <优劣>
2. 选项 B — <优劣>

## 决策
<选了哪个>

## 后果
<已知 trade-off>
```

## 与 Codex 协作的契约

- 每个 session 开头，Codex 先 `cat docs/README.md` 找到相关文档
- 改完代码，**必须**更新对应 `plans/` + `api/` 文档
- 任何"为什么这么写"的问题 → 翻 `decisions/`
- 上下文窗口不够？ → 不是问题，docs/ 是无限记忆

## 同步铁律

- 改完公共 API → 同步 `docs/api/`
- 改完部署方式 → 同步 `docs/deploy/`
- 加了新 env 变量 → 同步 `docs/env/`
- 改了 README → 同步 `docs/README.md` 索引
