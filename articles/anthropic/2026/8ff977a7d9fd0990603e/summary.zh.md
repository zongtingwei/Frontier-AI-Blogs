---
article_id: 8ff977a7d9fd0990603e
source_content_hash: a295c94ef5a9a417a765b9a2c08c82a4b7fb7eb4ff0b3fd32f3c06dae8ce7562
generated_at: '2026-12-04T12:15:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a295c94ef5a9a417a765
source_anchor: data typically refreshes within 4 hours but can take up to 24
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:39+00:00'
  source_content_hash: a295c94ef5a9a417a765b9a2c08c82a4b7fb7eb4ff0b3fd32f3c06dae8ce7562
  reading_scope: full_text
---

# 用量与成本分析 API 推出测试版

博客介绍，Usage and Cost Analytics API 当时以测试版提供，通过相同端点报告 Claude Console 和 Claude Enterprise 组织的 token 用量与成本。结果可按模型、工作区、API key（仅 Console）或请求对应的用户及服务账号筛选和分组，并分为每日、每小时或每分钟时间桶。请求需带 analytics-usage-cost-2026-08-24 标头；数据通常在 4 小时内刷新，也可能需要 24 小时。

**阅读价值：**可用于按模型、工作区或请求主体拆分用量与支出，并选择所需时间粒度制作成本分析或内部报表；文档也提供旧接口的迁移说明。

**证据与限制：**这是当时的测试版功能。原 Usage and Cost API 及 Claude Enterprise Analytics API 的用量和成本报告端点已转为旧版，但当时仍受支持；API key 维度仅限 Console。

[原文](https://claude.com/changelog/usage-cost-analytics-api)
