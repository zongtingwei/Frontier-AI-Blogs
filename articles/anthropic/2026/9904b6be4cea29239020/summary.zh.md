---
article_id: 9904b6be4cea29239020
source_content_hash: 840a6276fdf7bc93f24444432cff68af77023566b396f7c3cdb5187c8018e4fd
generated_at: '2026-12-04T12:18:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 840a6276fdf7bc93f244
source_anchor: maps your repository, sends agents to look for vulnerabilities, and
  has separate agents verify each finding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:24+00:00'
  source_content_hash: 840a6276fdf7bc93f24444432cff68af77023566b396f7c3cdb5187c8018e4fd
  reading_scope: full_text
---

# Claude Security 以插件形式进入 Claude Code（Beta）

博客介绍 Claude Security 现已作为插件在 Claude Code 中运行，处于 Beta 阶段，覆盖终端、VS Code 扩展和桌面应用。插件会映射仓库、派出代理查找漏洞并由独立代理验证每个发现，还可起草补丁文件供用户自行审阅和应用。用户可扫描整个代码库或提交前的改动，每次扫描计入用量。

**阅读价值：**说明如何在 Claude Code 中通过 /plugin 安装 claude-security 并用 /claude-security 运行扫描，适合想在提交前检查仓库或改动的开发者参考安装与使用步骤。

**证据与限制：**功能处于 Beta 阶段；博客未给出检出率、误报率或具体漏洞类型的评测数据；补丁需用户自行审阅，扫描结果不能替代安全审计。

[原文](https://claude.com/changelog/claude-security-plugin-beta)
