---
article_id: 719e755aacd17c33dd41
source_content_hash: 0756137e3331a8f58a716d3afb2ce592d84ae4f3a381b730888b9c6f5853f355
generated_at: '2026-11-13T06:54:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bd8475be34aaf2
source_anchor: Without skills, Claude’s ability to answer analytics questions accurately
  didn’t exceed 21% on our evals.
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic 如何用 Claude 支持自助数据分析

文章将自助分析的主要错误归结为业务概念与数据实体歧义、资料过时和检索失败，并介绍由权威数据集、语义层、成对的知识与流程技能及持续验证组成的内部方案。官方报告其95%的业务分析查询已自动化，总体准确率约95%，内部评测中加入技能后准确率从不超过21%升至95%以上。文章强调同步维护数据模型与技能文档，并通过消融实验、来源说明和用户纠错持续检查效果。

**阅读价值：**为数据团队提供具体建设顺序：先治理指标与数据源，再建立少量评测和知识路由，随后按收益增加复核、监控及自动维护。

**证据与限制：**数据来自内部业务与评测，不能视为其他组织的预期准确率；作者明确指出离线评测不等于线上表现，貌似合理却无人纠正的错误仍未得到可靠解决。

[原文](https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude)
