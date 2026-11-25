---
article_id: 44c8626624ee5ac8a8fe
source_content_hash: 01824c4e8b58215ec2d987503e1f8f6be656441ae0b042406649674ad8bc6152
generated_at: '2026-11-25T00:47:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 01824c4e8b58215ec2d9
source_anchor: an agent commonly does this follow-up work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:47:07+00:00'
  source_content_hash: 01824c4e8b58215ec2d987503e1f8f6be656441ae0b042406649674ad8bc6152
  reading_scope: full_text
---

# Claude Code PR 后续工作实操指南：/code-review、/ship 与 /steward 用法

博客介绍 Claude Code 团队在 PR 打开后用 agent 处理 CI 失败、评审意见、合并冲突等后续工作，以减少上下文切换。文章讲解个人级命令：/code-review 检查分支正确性 bug，/ship 自动提交推送、建 PR、评审并监控最长七天（修检查、解冲突、回复评论），/steward 只监控已有 PR。还说明如何用 CLAUDE.md、REVIEW.md、.claude/skills/ 目录沉淀团队规则，以及团队向管理员申请启用 Code Review、PR Steward 和 observe 模式审批策略的步骤。

**阅读价值：**开发者可按文中命令与规则文件模板，在不需管理员权限的情况下先在自己的 PR 上试用这些命令，并把重复出现的问题写成规则文件供团队评审；文中给出 observe 模式决策的复盘对照表和分阶段推广清单。

**证据与限制：**文中标注 PR Steward 与 Claude Approvals 为 beta，Code Review 为正式发布；watch 使用者自己的配额并在本地运行，Windows 不启动 watch，且仅监控自己打开的 PR。博客承认 agent 会漏检 bug，要求保留现有测试、扫描器和人工评审；调用 agent 的人对变更负责。涉及计费的功能（ultra 评审、classifier、override 策略）即使 observe 模式也可能产生费用。

[原文](https://claude.dev/blog/the-work-after-you-open-a-pr)
