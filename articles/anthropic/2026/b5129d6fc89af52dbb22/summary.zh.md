---
article_id: b5129d6fc89af52dbb22
source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
generated_at: '2026-12-31T05:26:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c5a58d856cb45eb352f1
source_anchor: It can review PRs, fix them, and decide what's ready to merge based
  on policies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:07+00:00'
  source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
  reading_scope: full_text
---

# Claude Ship 发布：自动审查、修复和批准 PR

博客介绍 Claude Ship（beta），由已正式发布的 Code Review、新增的 PR Steward 和 Claude Approvals 组成，覆盖 PR 审查、修复与批准决策。PR Steward 处理失败的 CI 检查、合并冲突和审查反馈但不批准合并；Claude Approvals 按仓库中的策略文件决定是否可合并，建议先以 observe-only 模式启用。开发者可在 Claude Code 中运行 /ship，管理员可按仓库开启并设置审查级别与支出上限。

**阅读价值：**了解如何用 /ship 命令或按仓库配置加速 PR 流程，包括设置审查级别、支出限制和以 observe 模式试运行批准策略的具体步骤。

**证据与限制：**PR Steward 与 Claude Approvals 为 beta，仅支持 GitHub 仓库；面向 Team 和 Enterprise 计划，不适用于 Zero Data Retention、HIPAA 配置或客户自管加密密钥的组织；按 token 计费会增加成本。Claude Ship 使用 AI，可能遗漏 bug 或安全漏洞。Claude Code 团队自报合并 PR 数量翻倍、回退比例下降逾 40%，属官方报告数据。

[原文](https://claude.com/resources/articles/introducing-claude-ship)
