# 04 · 代码库体检（Codebase Recon）

> 接手陌生项目的 5 步体检 SOP。先摸清结构、风险、核心链路，再动代码。

## 适用场景

- 接手别人的项目
- 隔了很久回来看自己的项目
- Codex 在新仓库里乱跑

## 5 步体检

### Step 1：项目结构

```bash
ls -la
cat README.md 2>/dev/null
cat package.json / requirements.txt / go.mod 2>/dev/null
```

记录：
- 技术栈（语言/框架/DB）
- 入口文件（`server.js` / `main.py` / `index.ts`）
- 目录约定（`src/`、`lib/`、`cmd/`）

### Step 2：依赖与脚本

```bash
# Node
cat package.json | jq '.scripts, .dependencies, .devDependencies'
# Python
cat requirements.txt && cat pyproject.toml 2>/dev/null
```

记录：
- 启动命令
- 测试命令
- 部署命令
- 关键依赖版本

### Step 3：核心链路追踪

从入口文件开始，顺着 imports 摸到核心模块。**重点看**：
- 路由/接口定义
- 数据模型（DB schema / ORM 定义）
- 外部 API 调用点
- 定时任务 / 后台 worker

### Step 4：风险点扫描

重点关注：
- ⚠️ `TODO` / `FIXME` / `XXX` 注释
- ⚠️ 长度异常的函数（>200 行）
- ⚠️ 重复代码（DRY 违反）
- ⚠️ 直接写死 magic number / 硬编码 URL
- ⚠️ 错误处理 `catch {}` 空块
- ⚠️ 注释掉的代码（说明之前改过什么）

### Step 5：测试与文档

- 有没有测试？覆盖率？
- 有没有 CI/CD？`.github/workflows/` ？
- 文档：`README.md` / `docs/` / `wiki` ？

## 体检报告模板

```markdown
# <项目名> 体检报告

## 1. 项目概况
- 技术栈：<Node 22 + Express 5 + MariaDB>
- 入口：<server.js>
- 启动：<pm2 start server.js>
- 部署：<SFTP + pm2 reload>

## 2. 核心链路
1. 用户请求 → <server.js>
2. 路由分发 → <routes/>
3. 业务处理 → <services/>
4. 数据访问 → <database-maria.js>
5. 返回结果

## 3. 风险点
- 🔴 <高风险>：<说明>
- 🟡 <中风险>：<说明>
- 🟢 <低风险>：<说明>

## 4. 待办
- [ ] <改 X>
- [ ] <修 Y>

## 5. 改动建议
- 改公共函数前先 <调用方扫描>
- 改 DB 前先 <备份>
```

## 反模式

| ❌ 上来就改 | ✅ 先体检，再列风险点 |
| ❌ 只看 README | ✅ 顺入口文件摸一遍真实结构 |
| ❌ 看代码不跑 | ✅ 起服务跑一下，看实际行为 |
