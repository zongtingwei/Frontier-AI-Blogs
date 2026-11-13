---
article_id: 6707bcac492ed9242ac7
source_content_hash: 4889b0d2b2eaf25c7168fd97f67e6200349332199f3e9737d5a9b69dde1a2fb8
generated_at: '2026-11-13T08:27:30+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 819ec911c7368e
source_anchor: The new /security-review command lets you run ad-hoc security analyses
  from your terminal before committing code.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Claude Code 自动化安全审查

文章介绍当时推出的 Claude Code 安全审查功能：开发者可在终端运行 /security-review 检查潜在漏洞，也可通过 GitHub Actions 在新建拉取请求时自动审查并留下修复建议。检查范围包括注入、权限、数据处理和依赖风险，支持定制误报过滤规则；Anthropic 自报曾借此发现并修复 DNS 重绑定相关远程代码执行漏洞及 SSRF 漏洞。

**阅读价值：**为团队将安全检查纳入提交前流程和 CI/CD 提供具体路径，并展示可定制规则与自动修复辅助的结合方式。

**证据与限制：**成效来自 Anthropic 内部案例，未提供检出率、误报率或独立对照评测，不能据此保证覆盖全部漏洞。

[原文](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
