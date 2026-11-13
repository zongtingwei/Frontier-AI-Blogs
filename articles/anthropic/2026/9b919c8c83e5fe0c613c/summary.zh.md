---
article_id: 9b919c8c83e5fe0c613c
source_content_hash: 840511037c3d9c0bb758f0dbbce63102ba713f38916ba8b25936b6b276d109b6
generated_at: '2026-11-13T06:30:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1eca9ab88776f4
source_anchor: Contribution data is calculated by matching Claude Code session activity
  with GitHub commits and PRs.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过贡献指标了解 Claude Code 的影响

文章介绍当时面向 Team 和 Enterprise 客户公开测试的 Claude Code 贡献指标，通过匹配会话活动与 GitHub 提交、PR，展示 AI 辅助的合并请求、提交代码行数及个人采用情况。系统仅将高置信度关联的代码计为辅助贡献，管理员可在现有分析面板查看。Anthropic 同时自报内部每位工程师每日合并 PR 数增加67%，并建议结合 DORA 等既有指标理解变化。

**阅读价值：**为工程团队建立 AI 使用与交付活动的关联视图提供参考，可用于观察采用分布，并与质量、稳定性和交付周期指标联合分析。

**证据与限制：**内部增长属于观察性自报，不能证明由 Claude Code 单独导致；PR 数和代码行数不能完整衡量生产率或质量，保守匹配也可能漏计辅助贡献。

[原文](https://claude.com/resources/articles/contribution-metrics)
