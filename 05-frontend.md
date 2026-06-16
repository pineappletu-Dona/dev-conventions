# 05 · 前端开发工作流

> 做页面、官网、Demo、产品原型的工作流。重点：UI 和结构质量 + 快速预览。

## 适用场景

- 产品 Demo / 快速原型
- 营销页 / 官网
- 内部工具前端
- 一次性活动页

## 工具栈

- **构建**：纯 HTML + Tailwind CDN / 或 Vite + React
- **预览**：`cloudstudio-deploy`（内置，部署到沙箱生成临时 URL）
- **UI 参考**：`brand-guidelines` skill（统一风格）

## 标准工作流

### Step 1：明确目标

- 页面类型（营销/工具/数据展示）
- 目标用户
- 关键交互（点击/搜索/筛选/导出）
- 数据来源（mock / 真实 API）

### Step 2：技术选型

| 场景 | 推荐 |
|------|------|
| 单页快速 Demo | HTML + Tailwind CDN |
| 多页 + 路由 | Vite + React + React Router |
| 复杂数据展示 | Vite + React + ECharts |
| 纯静态展示 | 纯 HTML |

### Step 3：搭建骨架

```
project/
├── index.html
├── js/
│   └── main.js           # 业务逻辑
├── css/
│   └── style.css         # 自定义样式
├── assets/
│   ├── logo.png
│   └── icons/
└── README.md
```

### Step 4：实现 + 联调

- 数据先用 mock，确认 UI OK
- 接真实 API 时，统一走 `js/api.js` 模块
- 关键状态（loading/error/empty）都要处理

### Step 5：部署预览

```bash
# 1. 启动本地服务
python -m http.server 8080

# 2. 调内置 cloudstudio-deploy skill
# 传 build/ 或项目根目录
# 自动得到沙箱 URL
```

## 反模式

| ❌ 上来就引一堆框架 | ✅ 简单页面不用框架 |
| ❌ 边写边改样式 | ✅ 先骨架再细节 |
| ❌ 不知道部署方式 | ✅ 写完用 cloudstudio-deploy 一键预览 |
| ❌ 自己造图床 | ✅ 图放 assets/，HTML 用相对路径 |

## 性能小抄

- 首屏 < 3s
- 主图用 `loading="lazy"`
- 大列表用虚拟滚动（>100 行）
- 不用 TS 除非项目本就用
