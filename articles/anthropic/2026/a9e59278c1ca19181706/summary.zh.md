---
article_id: a9e59278c1ca19181706
source_content_hash: 77ca47d39b2705b7e23f1f031a219201feafc64ee32017cf14a99fc0a3762831
generated_at: '2026-12-19T06:29:44+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 77ca47d39b2705b7e23f
source_anchor: to see usage and estimated spend by member, product, and model, and
  download
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:44+00:00'
  source_content_hash: 77ca47d39b2705b7e23f1f031a219201feafc64ee32017cf14a99fc0a3762831
  reading_scope: full_text
---

# Claude for Government 增加用量与费用视图

博客介绍，组织所有者可在 Breakdown 标签按成员、产品和模型查看用量及估算支出，并下载 CSV；该标签处于 beta，成员体验不变，Anthropic 管理的席位只显示用量。管理员可在 Settings > Config 开启同样处于 beta 的 Analytics API，其用量和成本端点与 Claude Enterprise 相同；符合条件的租户管理员还能跨组织查看分析，并创建一个可读取租户内各组织分析的 tenant usage key，两者均为 beta。

**阅读价值：**便于政府客户按成员、产品或模型核算使用情况，导出数据，并将用量与成本接入内部分析工具。

**证据与限制：**支出为估算值，相关功能均处测试阶段；跨组织视图和密钥仅面向符合条件客户的租户管理员，Anthropic 管理席位不提供支出数据。

[原文](https://claude.com/changelog/government-usage-and-spend-views)
