# 10 · 外部服务集成（MCP / Composio）

> 让 Codex 连接 GitHub、Notion、Slack、邮件、工单等真实业务系统。

## 适用场景

- 让 AI 自动读 GitHub issues / PR
- 自动同步 Notion 文档
- 自动发 Slack / 飞书通知
- 自动发邮件
- 自动读/写 工单系统
- 接 MCP 协议的任意外部服务

## 内置工具

- **`api-gateway`**（内置）— 通用 API 路由（通过 Maton）
- **MCP 配置**：`~/.workbuddy/mcp.json` — 装 MCP server
- **`api-gateway` skill** — 调用外部 API 的标准流程

## 标准工作流

### Step 1：明确目标

- 接哪个服务（GitHub / Notion / Slack / …）
- 做什么操作（读 / 写 / 双向同步）
- 频率（实时 / 定时 / 触发式）

### Step 2：选连接方式

| 方式 | 适用 | 工具 |
|------|------|------|
| **MCP server** | 通用、推荐 | `~/.workbuddy/mcp.json` |
| **Composio** | 200+ 现成集成 | `api-gateway` skill |
| **直调 API** | 简单一次性 | `WebFetch` + `curl` |
| **Webhook** | 外部推数据 | Express 端点 |

### Step 3：装 MCP server（推荐方式）

参考 WorkBuddy 官方文档 `~/.workbuddy/skills/skill-creator/` + 检查 mcp 配置：

```bash
# 1. 查 provider 官方文档
# 2. 拿正确的 command/args/env/headers
# 3. 写入 ~/.workbuddy/mcp.json
# 4. 引导用户去"自定义连接器"页"信任"启用
```

**MCP config 模板**：

```json
{
  "mcpServers": {
    "<name>": {
      "command": "npx",
      "args": ["-y", "<package>@latest"],
      "env": {
        "API_KEY": "<user-provided>"
      }
    }
  }
}
```

### Step 4：用 API Gateway 调

调内置 `api-gateway` skill，按其 workflow 操作（连接 → 鉴权 → 调用）。

### Step 5：副作用铁律（来自 00）

- 写操作（发消息 / 改文档 / 提 PR）→ **先问后做**
- 测试时用 sandbox / mock 别用真实账号
- 加 rate limit / 重试 / 失败告警

## 反模式

| ❌ 自己封装 SDK | ✅ 用 MCP / 现成集成 |
| ❌ 装完不测连通性 | ✅ 装完跑一个测试调用 |
| ❌ 把生产 key 写代码 | ✅ 走 env / secret manager |
| ❌ 写操作不确认 | ✅ 先 dry-run / 用户确认 |
| ❌ 接一堆没用服务 | ✅ 按需接入，越少越好 |

## 高频集成清单

| 服务 | 场景 | 推荐方式 |
|------|------|---------|
| GitHub | 读 issue / 自动 PR | `github` skill + MCP |
| Notion | 同步文档 / 数据库 | MCP / API |
| Slack | 通知 / 监控告警 | Webhook / MCP |
| 飞书 | 通知 / 文档 | `lark-unified` skill |
| 钉钉 | 通知 / 文档 | `dingtalk-unified` skill |
| 邮件 | 通知 / 报表 | SMTP / SendGrid |
| 数据库 | 读 / 写 | 直连 / MCP |
