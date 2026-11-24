---
article_id: b5129d6fc89af52dbb22
source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
generated_at: '2026-11-24T06:03:42+00:00'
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
  checked_at: '2026-11-24T06:03:41+00:00'
  source_content_hash: c5a58d856cb45eb352f1a85059ae73f701f0999b842c09f666e7ac1cd528cdae
  reading_scope: full_text
---

# Claude Ship 介绍：自动化 PR 审查、修复与批准

博客介绍 Claude Ship（beta），由已正式发布的 Code Review 和两个 beta 组件组成：PR Steward 处理失败的 CI 检查、合并冲突和审查反馈但不批准合并；Claude Approvals 依据仓库中的策略文件决定 PR 是否可批准。开发者可在 Claude Code 中用 /ship 命令处理自己的 PR，管理员可按仓库配置审查级别、运行时机和费用上限，并以 observe 模式先行试用。博客报告 Claude Code 团队 6 月至 9 月合并 PR 数量翻倍以上、回退比例下降超 40%，符合条件的 Claude Enterprise 组织可在 2027 年 1 月 15 日前申领至少 10,000 美元抵扣额度。

**阅读价值：**了解如何用 Claude Ship 自动化 PR 审查、修复与批准流程：包括 /ship 命令的用法、按仓库的管理员配置（审查级别、花费上限、observe 模式批准策略）、计费方式与可用性限制，便于评估是否在团队 GitHub 仓库中启用。

**证据与限制：**产品信息基于博客发布时的状态：Code Review 已正式发布，PR Steward 与 Claude Approvals 为 beta，仅支持 GitHub 仓库，限于 Claude Team 和 Enterprise 计划，不适用于 Zero Data Retention、HIPAA 配置或客户管理加密密钥的组织。合并 PR 增长和回退下降数据来自 Claude Code 团队自报，Claude Ship 使用 AI，可能遗漏 bug 或安全漏洞；使用按 token 计费会增加组织成本。

[原文](https://claude.com/resources/articles/introducing-claude-ship)
