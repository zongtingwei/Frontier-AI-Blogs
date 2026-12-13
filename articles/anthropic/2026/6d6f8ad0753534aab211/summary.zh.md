---
article_id: 6d6f8ad0753534aab211
source_content_hash: 68da0b4f28d0283f7e9b57c83238eb295e3cbb084652a6d9d987c51952be5e42
generated_at: '2026-12-13T12:33:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 68da0b4f28d0283f7e9b
source_anchor: merged pull requests to Claude Code's codebase more than doubled while
  the share that had to be reverted fell
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:22+00:00'
  source_content_hash: 68da0b4f28d0283f7e9b57c83238eb295e3cbb084652a6d9d987c51952be5e42
  reading_scope: full_text
---

# Claude Code 团队如何做代码评审

博客介绍 Claude Code 团队在 agent 大量生成代码后的代码评审流程：评审前移为持续进行的多层自动化检查，包括 Claude 代码评审、多 agent 投票验证 findings、安全评审、CI 和按风险分层的人工审批。6 月到 9 月合并 PR 翻倍以上，revert 占比下降超过 40%。团队还通过把历史事故做成 eval、设置评审轮次上限、限制重复 findings 等方式解决评审不收敛和噪声问题。

**阅读价值：**展示了 AI 编码团队评审流程的具体设计：风险分层规则、CLAUDE.md 与 REVIEW.md 的写法、收敛控制手段，以及可复制的分步落地清单，对想让 agent 开 PR 的团队有直接参考价值。

**证据与限制：**数据来自 Anthropic 内部仓库的自报统计（如 PR 数、revert 率、59% 重复 findings 比例），其流程依赖 Claude Code 自身工具链与高覆盖自动化基础设施，普通团队难以直接复现同等效果；产品可用性以博客发布时为准。

[原文](https://claude.dev/blog/solving-code-review-at-anthropic)
