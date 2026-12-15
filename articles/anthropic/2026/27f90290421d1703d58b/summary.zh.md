---
article_id: 27f90290421d1703d58b
source_content_hash: 8792dda6e044b6abdcf9a62751c5f3bc55d24520aac788d2ae775ccc9bc82301
generated_at: '2026-12-15T03:52:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8792dda6e044b6abdcf9
source_anchor: the router chooses Claude Haiku 5.5, Claude Sonnet 5.5, or Claude Opus
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:08+00:00'
  source_content_hash: 8792dda6e044b6abdcf9a62751c5f3bc55d24520aac788d2ae775ccc9bc82301
  reading_scope: full_text
---

# Claude Enterprise 模型路由器测试版

博客介绍，Claude Enterprise 管理员可在组织模型设置中启用模型路由器。用户在模型选择器中选用 Auto 后，系统会依据每个新对话的首条消息，在 Claude Haiku 5.5、Sonnet 5.5、Opus 5.5 及相应 effort level 间选择，成员仍可随时切换模型。Auto 可设为全组织或指定自定义角色的默认值，并覆盖统一 Claude 体验中的相关模型与 effort 限制。

**阅读价值：**帮助组织管理员评估自动选模型的配置方式、默认权限影响及按实际所选模型标准费率计费的成本差异。

**证据与限制：**当时仅处于 beta，且并非所有组织都有资格；成本影响因组织而异，博客未提供路由准确率或节省费用的数据。

[原文](https://claude.com/changelog/auto-model-router-beta)
