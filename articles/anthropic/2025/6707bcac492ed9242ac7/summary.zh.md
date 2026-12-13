---
article_id: 6707bcac492ed9242ac7
source_content_hash: cee4b8de720fe8eb1a316cab2658525548755f2b5856a0fab187b61dce6b8850
generated_at: '2026-12-13T12:37:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cee4b8de720fe8eb1a31
source_anchor: Today we're introducing automated security reviews in Claude Code.
  Using our GitHub Actions integration and a new /security-review command
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:16+00:00'
  source_content_hash: cee4b8de720fe8eb1a316cab2658525548755f2b5856a0fab187b61dce6b8850
  reading_scope: full_text
---

# Claude Code 推出自动化安全审查功能

博客介绍 Claude Code 新增两项安全审查功能：终端中的 /security-review 命令可在提交前检测 SQL 注入、XSS、认证授权缺陷、不安全数据处理和依赖漏洞，并可实施修复；GitHub Action 则在每次新 pull request 打开时自动审查代码变更，支持自定义规则过滤误报并在 PR 内联评论。Anthropic 自报该 Action 已在实际使用中发现并修复了内部代码中的 DNS rebinding 远程代码执行漏洞和 SSRF 漏洞。

**阅读价值：**开发者可了解如何在提交前运行临时安全分析，以及如何将自动安全审查集成到 CI/CD 和 PR 流程中，配置步骤见官方文档。

**证据与限制：**博客发布时两项功能面向所有 Claude Code 用户，具体检测能力和误报情况依赖官方自报案例，未提供独立评测数据。

[原文](https://claude.com/resources/articles/automate-security-reviews-with-claude-code)
