---
name: codex-dev-suite
description: Codex/AI 编程工具的一站式调度 Skill。覆盖 10 大开发场景（流程约束/Skill创建/项目上下文/代码库体检/前端开发/Web测试/CI修复/安全检查/文档同步/外部服务集成）+ 1 套开发规范守则。用户说一句"装/用/调 X"类指令，自动识别场景并调度对应工作流，避免逐个安装/逐个调用的繁琐。适用于：Codex 配套工作流搭建、AI 编程工作流集成、Agent 工具链收敛。
---

# Codex Dev Suite

## Overview

把 10 类开发工具的安装/调用收敛为一个 Skill。用户不再需要逐个安装或记忆命令，按自然语言触发，自动分发到对应工作流。同时内嵌一套开发规范守则（铁律 + 流程 + 反模式），作为所有 agent 行为的底盘。

## 核心机制：意图分发

接收用户一句话后，按下表匹配 → 调用对应工作流或 skill。

| 触发关键词（任意命中） | 场景 | 调度目标 |
|----------------------|------|---------|
| 流程约束、规范、TDD、先计划再写、Codex 上来就乱改 | 01 开发流程约束 | `references/01-workflow-guard.md` |
| 创建 skill、新建 skill、skill 模板、优化 skill | 02 Skill 创建 | 内置 `skill-creator` + `references/02-skill-builder.md` |
| 项目上下文、planning、Markdown 计划、丢上下文 | 03 项目上下文 | `references/03-context-files.md`（Planning with Files 自建版） |
| 接手陌生项目、代码体检、codebase recon、风险扫描 | 04 代码库体检 | `references/04-codebase-recon.md` |
| 前端开发、页面、官网、Demo、原型、UI | 05 前端开发 | 内置 `cloudstudio-deploy` + `references/05-frontend.md` |
| Web 测试、浏览器自动化、点页面、复现 bug、Playwright | 06 Web 测试 | 内置 `browser-use` + `references/06-web-testing.md` |
| CI 修复、PR 红、GitHub Actions、gh-fix-ci | 07 CI 修复 | `references/07-ci-fix.md` |
| 安全检查、登录、支付、注入、security | 08 安全检查 | 内置 `skills-security-check` + `references/08-security.md` |
| 文档同步、README 同步、接口说明、env 同步 | 09 文档同步 | `references/09-docs-sync.md` |
| MCP、Composio、连 GitHub/Notion/Slack、API 集成 | 10 外部服务集成 | 内置 `api-gateway` + `references/10-mcp.md` |
| 规范、守则、铁律、反模式、don't、禁止 | 守则 | `references/00-dev-laws.md`（**任何场景前必读**） |

## 标准调度流程

**Step 1：识别场景** — 扫描用户输入，匹配上表关键词；命中多个则按"最具体优先"原则（如"修复 PR 失败"比"流程约束"更具体 → 走 07）。

**Step 2：加载守则** — 任何场景执行前，**必须先读** `references/00-dev-laws.md`，遵守其中的铁律（特别是"修 3 轮未根治先查日志/DB"）。

**Step 3：分发执行**
- 命中内置 skill → 调 `Skill` 工具直接执行
- 命中自建工作流 → 读 `references/<N>-xxx.md` 后按其 SOP 执行
- 同时需要多个 → 串行调度，每步给用户简短反馈

**Step 4：反馈与记录**
- 完成一句话任务后，给用户 1-2 句结果摘要
- 涉及新发现/新坑 → 追加到 `~/.workbuddy/MEMORY.md`（用户级）或 `D:\WorkBuddy\<项目>\.workbuddy\memory\YYYY-MM-DD.md`（项目级）

## 安装/补齐 SOP

如用户说"按 10 类装齐"或"新手按顺序装"，按以下顺序：

```
1. 01 流程约束 → 自建（必装）
2. 02 Skill 创建 → 已内置 skill-creator
3. 03 项目上下文 → 自建 references/03-context-files.md 即可
4. 04 代码库体检 → 自建（推荐）
5. 05 前端开发 → 已内置 cloudstudio-deploy
6. 06 Web 测试 → 已内置 browser-use
7. 07 CI 修复 → 自建（推荐）
8. 08 安全检查 → 已内置 skills-security-check
9. 09 文档同步 → 自建（推荐）
10. 10 外部服务集成 → 已内置 api-gateway
```

判定标准：WorkBuddy 内置有的 → 直接用；没有的 → 写一个 `references/<N>-xxx.md` 工作流 + 必要时加 `scripts/` 脚本。

## 守则（00）：开发铁律

详见 `references/00-dev-laws.md`。**最关键 3 条**：

1. **修 3 轮未根治** → 停止猜代码，先查日志/DB/上游数据源
2. **改公共函数前** → 先确认调用方范围，否则牵一发动全身
3. **所有外部副作用操作**（发消息、删数据、推 main）→ 先问后做

## 调用示例

```
用户："Codex 上来就乱改代码"
→ 命中 01 → 读 00 守则 → 读 01 工作流 → 引导用户建 TDD + 计划-实现-测试-审查四步

用户："装齐那 10 类 skill"
→ 进入「安装/补齐 SOP」→ 逐项检查/安装 → 输出清单

用户："PR 红了一半，怎么修"
→ 命中 07 → 调内置 github skill 拉日志 → 读 07 工作流定位失败原因

用户："给我写个开发守则"
→ 命中 守则 → 读 00 守则 + 生成定制版 → 写入用户记忆
```

## Resources

### references/（**核心**）

- `00-dev-laws.md` — 开发铁律（修 3 轮先查日志、副作用先问、外部操作谨慎）
- `01-workflow-guard.md` — TDD/计划-实现-测试-审查 4 步工作流
- `02-skill-builder.md` — Skill 创建/优化/测试 SOP（基于 skill-creator）
- `03-context-files.md` — Planning with Files 自建版（需求/计划/决策写 Markdown）
- `04-codebase-recon.md` — 接手陌生项目的 5 步体检（结构/风险/核心链路/依赖/测试）
- `05-frontend.md` — 前端原型/Demo/部署工作流
- `06-web-testing.md` — 浏览器自动化测试 SOP
- `07-ci-fix.md` — PR/CI 失败自动诊断与修复
- `08-security.md` — 登录/支付/数据相关项目的安全边界清单
- `09-docs-sync.md` — 代码改完顺手同步 README/接口/env 文档
- `10-mcp.md` — MCP 集成与外部服务连接 SOP

### scripts/

- `dispatch.py` — 意图识别 + 分发核心（CLI：`python dispatch.py "用户原话"`）
- `install_check.py` — 检查 10 类 skill 的安装情况，输出缺失清单

---

**使用本 Skill 前**：先读 `references/00-dev-laws.md`。
