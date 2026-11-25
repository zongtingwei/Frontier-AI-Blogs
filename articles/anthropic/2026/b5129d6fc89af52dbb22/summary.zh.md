---
article_id: b5129d6fc89af52dbb22
source_content_hash: a03364ea6aba77c1653e3b812476bd2f8cb5ec2697c3aeb846b821ce9810d7e6
generated_at: '2026-11-25T00:47:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a03364ea6aba77c1653e
source_anchor: Claude can now review pull requests, fix them, and approve the ones
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:47:08+00:00'
  source_content_hash: a03364ea6aba77c1653e3b812476bd2f8cb5ec2697c3aeb846b821ce9810d7e6
  reading_scope: full_text
---

# Claude Ship 介绍：PR 自动审查、修复与批准（beta）

博客介绍 Claude Ship，由已正式发布的 Code Review 和两个 beta 组件 PR Steward、Claude Approvals 组成，覆盖 PR 的审查、修复与按仓库策略文件的批准决策。PR Steward 处理失败的 CI、合并冲突和审查反馈但不批准或合并；开发者可在 Claude Code 中用 /ship 命令尝试，团队可按仓库配置审查级别、花费上限和 observe 模式。官方报告 Claude Code 团队 6 至 9 月合并 PR 数量翻倍以上、回退比例下降超过 40%。

**阅读价值：**了解 Claude Ship 三个组件的分工、配置方式（仓库级审查级别、spend limits、observe 模式）与计费方式，可用于评估是否在 GitHub 仓库中引入自动化 PR 流程；符合条件的 Claude Enterprise 组织可申领至少 10,000 美元、需在申领后 30 天内使用的 credits（申领截止 2027 年 1 月 15 日）。

**证据与限制：**PR Steward 和 Claude Approvals 在博客发布时为 beta；产品仅支持 GitHub 仓库，不适用于 Zero Data Retention、HIPAA 配置或客户自管加密密钥的组织。效率数据为 Anthropic 官方自报且仅涉及其 Claude Code 团队；官方提示 AI 审查可能遗漏 bug 或安全漏洞；客户反馈为自述，无独立验证。

[原文](https://claude.com/resources/articles/introducing-claude-ship)
