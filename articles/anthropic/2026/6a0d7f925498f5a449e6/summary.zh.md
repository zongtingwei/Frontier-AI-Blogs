---
article_id: 6a0d7f925498f5a449e6
source_content_hash: d3986576a736d6c7f598c9cf7e55f2c09435d484270013620f4f0ff04970da99
generated_at: '2026-12-09T00:48:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3986576a736d6c7f598
source_anchor: the rate at which we revert changes went down by about two thirds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:43+00:00'
  source_content_hash: d3986576a736d6c7f598c9cf7e55f2c09435d484270013620f4f0ff04970da99
  reading_scope: full_text
---

# Anthropic 介绍 Claude Approvals 与 Code Review 如何支撑 PR 数量每45天翻倍

博客介绍 Anthropic 从2026年6月到10月，PR 数量约每45天翻倍，团队为此构建了 Claude Approvals（确定性审批策略系统）与 Code Review（用12个月历史事故、reverts、公开 issue 等结果数据训练的评测集优化）。据官方报告，revert 率下降约三分之二，落地变更数增长七倍以上；到11月初，96% 的变更由一名或更少人类审批合入，约三分之一完全无人审。系统还包括 PR Steward 工具处理合并冲突与测试失败，以及每日监控指标的外层反馈循环用于调整风险分类器。

**阅读价值：**展示了一套基于结果数据（事故、回滚、canary 失败）构建评测集、再按风险分级决定人工审批层级的工程流程，包括按文件夹/项目嵌套策略、零人工审批的启用条件与团队信任建设的经验，可供设计 AI 辅助代码审查流水线参考。

**证据与限制：**数据为 Anthropic 自报的内部指标与官方博客数字，未独立验证；Code Review“捕获近80%真实事故”指其自建评测集上的结果；适用于其特定代码库与产品形态，作者指出跨产品统一风险分类不可行，需按项目定制策略。

[原文](https://claude.dev/blog/our-prs-doubled-every-45-days)
