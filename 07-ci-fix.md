# 07 · CI 修复（GitHub Actions / GitLab CI）

> PR 爆红时自动读日志、定位失败原因、给修复方案。

## 适用场景

- GitHub Actions PR 红
- GitLab CI pipeline 失败
- 任何 CI/CD 系统报错

## 工具

- **`github`**（内置 skill）— `gh run view / gh pr checks`
- **GitLab CI** — `glab ci view` / API
- **本地复现** — 直接拉代码到本地跑同样命令

## 标准工作流

### Step 1：拉失败日志

```bash
# GitHub
gh pr checks <PR>
gh run view <run-id> --log-failed

# GitLab
glab ci view --pipeline-id <id> --log-failed
```

### Step 2：分类失败原因

| 类别 | 典型表现 | 修复方向 |
|------|---------|---------|
| 依赖问题 | `Cannot find module` / `Resolution error` | 锁文件 / 装包 / 升版 |
| 测试失败 | 单元/集成测试红 | 改测试或改代码 |
| 编译错误 | TS / Babel / Webpack 报错 | 改代码 |
| Lint 报错 | ESLint / Prettier | `npm run lint:fix` |
| 部署失败 | SSH / Docker push / 镜像构建 | 检查 secrets / 网络 |
| 缓存问题 | 旧的 build artifact | 清缓存重跑 |
| 竞态条件 | 偶发失败 | 加 retry / 排查共享状态 |

### Step 3：定位到代码

- 报错有文件:行号 → 直接跳
- 报错是依赖 → 看 `package-lock.json` 最近变化
- 报错是 test → 跑单个测试：`npm test -- <pattern>`

### Step 4：本地复现

```bash
# 装干净依赖
rm -rf node_modules && npm ci

# 跑同样的 CI 命令
npm test
npm run build
```

### Step 5：修复 + 验证

- 改完本地跑通
- push → CI 自动重跑
- 截图存证

## 反模式

| ❌ 瞎改代码 | ✅ 先看日志，分类后再动手 |
| ❌ 改完不跑本地 | ✅ 本地复现成功再 push |
| ❌ CI 红了就 re-run | ✅ re-run 是最后手段，治标不治本 |
| ❌ 改依赖不锁版本 | ✅ 锁版本，写清楚为什么 |

## 高频坑

- **`npm ci` vs `npm install`** — CI 必须用 `ci`，按 lock 文件装
- **Node 版本** — CI 用 `.nvmrc` / `engines` 锁版本
- **时区** — 定时任务在 UTC，跟本地不一样
- **并发** — PR 触发的工作流并发太多被 throttle
