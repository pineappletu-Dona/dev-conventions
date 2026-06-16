# 09 · 文档同步（Docs Sync）

> 每次改完代码，顺手同步 README、接口说明、环境变量、部署文档。

## 适用场景

- 任何改完代码后
- 加新功能 / 改 API / 改环境变量 / 改部署方式

## 4 类必同步文档

| 触发动作 | 同步目标 |
|---------|---------|
| 改公共 API | `docs/api/` |
| 加/改 env 变量 | `docs/env/` 或 `.env.example` |
| 改部署流程 | `docs/deploy/` |
| 改使用方式 | `README.md` |

## 标准流程

### Step 1：触发识别

- 改了 `routes/` → API 文档要更新
- 改了 `process.env.XXX` → env 文档要更新
- 改了 `Dockerfile` / `nginx.conf` / `pm2` 配置 → 部署文档要更新
- 改了 `package.json` scripts → README 要更新

### Step 2：找对应模板

```
docs/
├── README.md                # 总索引
├── api/
│   └── <endpoint>.md        # 每个端点一份
├── env/
│   └── README.md            # 所有环境变量说明
├── deploy/
│   └── <env>.md             # 每种环境一份（dev/staging/prod）
└── changelog/
    └── CHANGELOG.md         # 改了什么
```

### Step 3：自动生成

- API 文档：从代码注释/JSDoc 自动生成（Swagger / apidoc）
- env 文档：维护 `.env.example` + 注释
- 部署文档：手写 + 截图

### Step 4：提交

- 文档改动和代码改动放**同一个 PR**
- 标题加 `[docs]` 标签
- 评审重点看"用户能照着做吗"

## 最小模板

### API 文档（`docs/api/<endpoint>.md`）

```markdown
# <端点名>

## 接口
POST /api/v1/users

## 请求
{
  "username": "string",
  "password": "string"
}

## 响应（200）
{
  "id": 123,
  "username": "string"
}

## 错误
- 400 参数错误
- 401 未认证
- 500 服务器错误

## 示例
curl -X POST ...
```

### env 文档（`docs/env/README.md`）

```markdown
# 环境变量

| 变量名 | 必填 | 默认 | 说明 |
|--------|------|------|------|
| DB_HOST | ✅ | localhost | 数据库地址 |
| DB_PORT | ✅ | 3306 | 数据库端口 |
| JWT_SECRET | ✅ | - | JWT 签名密钥 |
```

## 反模式

| ❌ 改代码不更新文档 | ✅ 同一个 PR 同步 |
| ❌ 文档和代码两套 | ✅ 自动生成 + 注释驱动 |
| ❌ README 写一次再没动过 | ✅ 改使用方式就改 README |
| ❌ env 变量散落在代码 | ✅ 集中维护 `.env.example` |
