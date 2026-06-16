#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex-dev-suite dispatch core.

Receives a user instruction (one sentence), matches it to a scenario in the
10-category Codex skill list, and prints the dispatch plan.

Usage:
    python dispatch.py "Codex 上来就乱改代码"
    python dispatch.py --check         # check install status of 10 categories
"""

import sys
import io
import json
import re
from pathlib import Path

# Force UTF-8 output on Windows consoles that default to GBK
if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if hasattr(sys.stderr, "buffer"):
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

SKILL_ROOT = Path(__file__).resolve().parent.parent

# 10 categories with their keyword triggers
CATEGORIES = [
    {
        "id": "00",
        "name": "开发铁律 / 守则",
        "triggers": ["守则", "规范", "铁律", "反模式", "don't", "禁止", "dev laws"],
        "ref": "references/00-dev-laws.md",
        "dispatch": "read 00-dev-laws.md first; obey 5 iron rules before any action",
    },
    {
        "id": "01",
        "name": "01 开发流程约束",
        "triggers": ["流程约束", "TDD", "先计划", "Codex 上来就乱改", "上来就改", "乱改", "计划-实现-测试-审查"],
        "ref": "references/01-workflow-guard.md",
        "dispatch": "enforce Plan-Build-Test-Review workflow; produce docs/plan-<feature>.md first",
    },
    {
        "id": "02",
        "name": "02 Skill 创建",
        "triggers": ["创建 skill", "新建 skill", "skill 模板", "优化 skill", "写个 skill"],
        "ref": "references/02-skill-builder.md",
        "dispatch": "use builtin skill-creator; init → write SKILL.md → validate → package",
    },
    {
        "id": "03",
        "name": "03 项目上下文",
        "triggers": ["项目上下文", "planning with files", "planning", "Markdown 计划", "丢上下文", "planning with files"],
        "ref": "references/03-context-files.md",
        "dispatch": "create docs/{requirements,plans,decisions,api,env,deploy}/ structure",
    },
    {
        "id": "04",
        "name": "04 代码库体检",
        "triggers": ["接手陌生项目", "代码体检", "codebase recon", "风险扫描", "体检", "新项目", "陌生项目"],
        "ref": "references/04-codebase-recon.md",
        "dispatch": "5-step recon: structure → deps → core path → risk scan → test/doc",
    },
    {
        "id": "05",
        "name": "05 前端开发",
        "triggers": ["前端", "页面", "官网", "Demo", "原型", "UI", "前端开发", "做个页面"],
        "ref": "references/05-frontend.md",
        "dispatch": "HTML+Tailwind CDN or Vite+React; preview via builtin cloudstudio-deploy",
    },
    {
        "id": "06",
        "name": "06 Web 测试",
        "triggers": ["Web 测试", "浏览器自动化", "点页面", "复现 bug", "Playwright", "浏览器测试"],
        "ref": "references/06-web-testing.md",
        "dispatch": "use builtin browser-use; screenshot + console + network 3-piece set",
    },
    {
        "id": "07",
        "name": "07 CI 修复",
        "triggers": ["CI 修复", "PR 红", "GitHub Actions", "gh-fix-ci", "CI 失败", "pipeline 失败", "PR 爆红"],
        "ref": "references/07-ci-fix.md",
        "dispatch": "gh run view --log-failed → categorize → reproduce locally → fix",
    },
    {
        "id": "08",
        "name": "08 安全检查",
        "triggers": ["安全检查", "登录", "支付", "注入", "security", "后台", "XSS", "SQL 注入"],
        "ref": "references/08-security.md",
        "dispatch": "use builtin skills-security-check; checklist: auth, authz, input, transport, audit",
    },
    {
        "id": "09",
        "name": "09 文档同步",
        "triggers": ["文档同步", "README 同步", "接口说明", "env 同步", "neat-freak", "docs sync", "同步文档"],
        "ref": "references/09-docs-sync.md",
        "dispatch": "sync 4 doc types: api/, env/, deploy/, README.md in same PR",
    },
    {
        "id": "10",
        "name": "10 外部服务集成",
        "triggers": ["MCP", "Composio", "连 GitHub", "连 Notion", "连 Slack", "API 集成", "外部服务", "集成服务"],
        "ref": "references/10-mcp.md",
        "dispatch": "edit ~/.workbuddy/mcp.json; use builtin api-gateway; side-effect first-ask rule",
    },
]


def dispatch(text: str) -> dict:
    """Match user text to the most specific category."""
    text_lower = text.lower()
    matches = []
    for cat in CATEGORIES:
        for kw in cat["triggers"]:
            if kw.lower() in text_lower:
                matches.append((cat, kw))
                break
    if not matches:
        return {
            "matched": False,
            "hint": "未匹配到 10 大场景，请用更具体的关键词。常见触发词：流程约束/Codex 乱改/创建 skill/项目上下文/接手项目/前端/复现 bug/CI 红/安全/文档同步/MCP 集成",
            "categories": [c["name"] for c in CATEGORIES],
        }
    # most specific: longest matched keyword wins
    matches.sort(key=lambda x: -len(x[1]))
    cat, kw = matches[0]
    return {
        "matched": True,
        "category_id": cat["id"],
        "category_name": cat["name"],
        "trigger": kw,
        "ref_file": str(SKILL_ROOT / cat["ref"]),
        "dispatch_plan": cat["dispatch"],
        "all_matches": [m[0]["name"] for m in matches],
    }


def check_install() -> dict:
    """Check installation status of 10 categories (builtins vs self-built)."""
    builtin_map = {
        "02": "skill-creator",
        "05": "cloudstudio-deploy",
        "06": "browser-use",
        "08": "skills-security-check",
        "10": "api-gateway",
    }
    report = []
    for cat in CATEGORIES:
        ref_path = SKILL_ROOT / cat["ref"]
        status = "✅ 自建完成" if ref_path.exists() else "❌ 自建缺失"
        builtin = builtin_map.get(cat["id"])
        if builtin:
            status += f" / 内置 {builtin} 可用"
        report.append({
            "id": cat["id"],
            "name": cat["name"],
            "status": status,
        })
    return {"report": report}


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python dispatch.py \"<用户原话>\"")
        print("  python dispatch.py --check")
        sys.exit(1)

    if sys.argv[1] == "--check":
        result = check_install()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    text = " ".join(sys.argv[1:])
    result = dispatch(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
