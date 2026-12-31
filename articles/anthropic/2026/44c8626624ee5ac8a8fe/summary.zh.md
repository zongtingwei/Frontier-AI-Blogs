---
article_id: 44c8626624ee5ac8a8fe
source_content_hash: 82ad3bb570f2a6c929d2a9d138dc6f017300328d9a54512ff175dccd52481f70
generated_at: '2026-12-31T05:26:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 82ad3bb570f2a6c929d2
source_anchor: After you open a pull request, hand the follow up to Claude Code using
  /ship. Here's how to dial in your preferences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:09+00:00'
  source_content_hash: 82ad3bb570f2a6c929d2a9d138dc6f017300328d9a54512ff175dccd52481f70
  reading_scope: full_text
---

# 用 Claude Code 的 /ship、/steward 与 Claude Ship 打理 PR 的实操指南

博客介绍 Claude Ship 的三个代理（Code Review、PR Steward、Claude Approvals）及本地命令：/code-review 在推送前审查分支和未提交改动，/ship 自动提交、建 PR、审查并最长盯 PR 七天处理失败检查、冲突和评审意见，/steward 对已存在的 PR 只做看护。文中给出命令变体（如 /code-review --fix、/ship high、+bot）以及 CLAUDE.md、REVIEW.md、.claude/skills/ 下 SKILL.md 和 .claude/approvals.yml 各规则文件的写入与读取方式。

**阅读价值：**适合无管理员权限的开发者按步骤自行配置仓库，把 PR 后续杂事交给代理处理；文中表格明确了每类重复问题应写入哪个文件、由哪个工具读取，并附 observe 模式策略示例和上线前后的核对清单。

**证据与限制：**适用对象是使用 GitHub 且无管理员权限的开发者或技术负责人；/ship 以本人身份在本机运行并消耗个人配额，Windows 上不会启动 watch，watch 期间基分支可合并的人能在本机执行命令，需仅在信任的仓库使用。AI 可能漏检 bug 和安全问题，应保留现有测试、扫描器和评审；Claude 的批准在 GitHub 上算真实批准，使用 override 的策略会产生 Code Review 计费。

[原文](https://claude.dev/blog/the-work-after-you-open-a-pr)
