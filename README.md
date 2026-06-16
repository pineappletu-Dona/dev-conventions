# Kaifa Yue Su / 开发约束 Skill

> **Codex / AI 编程工具的"使用说明书"** — 10 大场景工作流 + 1 套开发铁律守则

让 AI 编程工具（Codex / Cursor / Copilot / Claude Code 等）不再"裸用就乱改"，按场景分发的标准工作流 + 不可违反的守则。

## 📦 内容

| 文件 | 用途 |
|------|------|
| `SKILL.md` | 入口 — 11 场景关键词 → 自动分发表 |
| `00-dev-laws.md` | **守则**（必读）— 5 铁律 + 反模式 + 4 步流程 |
| `01-workflow-guard.md` | 01 开发流程约束（TDD / 计划-实现-测试-审查） |
| `02-skill-builder.md` | 02 Skill 创建 SOP |
| `03-context-files.md` | 03 项目上下文（Planning with Files） |
| `04-codebase-recon.md` | 04 接手陌生项目 — 5 步体检 |
| `05-frontend.md` | 05 前端开发 |
| `06-web-testing.md` | 06 Web 测试 / 浏览器自动化 |
| `07-ci-fix.md` | 07 CI 修复 / PR 失败诊断 |
| `08-security.md` | 08 安全检查 |
| `09-docs-sync.md` | 09 文档同步 |
| `10-mcp.md` | 10 外部服务集成（MCP / Composio） |
| `dispatch.py` | 意图分发脚本（CLI：`python dispatch.py "<原话>"`） |

## 🚀 快速开始

```bash
# 1. 查安装情况
python dispatch.py --check

# 2. 一句话分发
python dispatch.py "Codex 上来就乱改代码"
# → 命中 01 开发流程约束

# 3. 按分发结果读对应工作流文件
# references/01-workflow-guard.md
```

## 🎯 适用对象

- 使用 Codex / Cursor / Copilot / Claude Code 等 AI 编程工具
- 想规范 Agent 协作（不让 AI 上来就乱改）
- 需要把"踩过的坑"沉淀成可复用的守则

## 📐 设计原则

- **不重造轮子** — WorkBuddy 内置 skill（skill-creator / cloudstudio-deploy / browser-use / skills-security-check / api-gateway）直接复用
- **缺的工作流**用 `references/<N>-xxx.md` 承载，不写脚本（轻量、好维护）
- **`00-dev-laws.md` 必读** — 任何场景执行前都要过铁律
- **意图分发表** — 11 行关键词表，最具体优先

## 🔗 相关

- 父项目：[product-dev-workflow](https://github.com/pineappletu-Dona/public-Skill-PD)
- 配套：[dual-agent-architecture](https://github.com/pineappletu-Dona/...)

---

_最后更新：2026-06-16_
