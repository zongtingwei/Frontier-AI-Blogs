---
article_id: 9b3041f605384154769b
source_content_hash: f934b242ec7292ff388dd742307f0d3421556de887356fff53f9a0c71bf58fbb
generated_at: '2026-12-04T12:17:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f934b242ec7292ff388d
source_anchor: generates output more than 30% faster, and costs up to 30% less
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:01+00:00'
  source_content_hash: f934b242ec7292ff388dd742307f0d3421556de887356fff53f9a0c71bf58fbb
  reading_scope: full_text
---

# Claude Sonnet 5.5 发布及 API 注意事项

博客将 Claude Sonnet 5.5 定位为 Claude Opus 5.5 的更快、低成本补充，官方报告其较 Sonnet 5 输出速度提高逾30%，同价下多数工作成本最高降低30%；价格标为每百万 tokens 2/10美元，缓存读取0.20美元。它侧重范围明确的日常任务、修复缺陷及文档、幻灯片和表格，并是首个随最强能力模型同类网络防护与回退机制发布的 Sonnet，登陆 Claude API、Amazon Bedrock、AWS 上 Claude Platform、Google Cloud 和 Microsoft Foundry。

**阅读价值：**API 用户迁移时需将关闭前置思考的设置改为 `thinking: {"type": "between_tools"}`（high effort 或更低），不能使用 `disabled`；`tool_choice` 的 `any` 和 `tool` 会返回400错误，思考块仅能由生成账户或关联账户回传。

**证据与限制：**速度和成本均为官方表述，其中成本改善以“多数工作”和“最高”为限，博客未附基准任务、测量方法或独立复测，不能视为所有负载的保证。

[原文](https://claude.com/changelog/claude-sonnet-5-5)
