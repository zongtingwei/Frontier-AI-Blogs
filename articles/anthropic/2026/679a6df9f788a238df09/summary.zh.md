---
article_id: 679a6df9f788a238df09
source_content_hash: f5e47f9cd7a7e7157fe7c3583340c03ab84079d839cc3e5c13c20e7842491436
generated_at: '2026-12-22T05:57:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f5e47f9cd7a7e7157fe7
source_anchor: if you have ZDR and aren't eligible to use it with Opus 5.6
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:01+00:00'
  source_content_hash: f5e47f9cd7a7e7157fe7c3583340c03ab84079d839cc3e5c13c20e7842491436
  reading_scope: full_text
---

# Claude Opus 5.6 默认要求数据保留

该更新说明介绍 Claude Opus 5.6 默认要求数据保留，无论通过 Anthropic 直接使用还是经云服务商使用。若用户在 Claude API 上启用 ZDR（零数据保留）但不符合与 Opus 5.6 搭配使用的条件，请求会返回错误，直到开启数据保留。

**阅读价值：**帮助使用 ZDR 的 API 用户了解调用 Claude Opus 5.6 前需调整数据保留设置，避免请求报错。

**证据与限制：**仅为简短更新说明，未说明具体保留时长、适用条件细节或对其他模型的影响。

[原文](https://claude.com/changelog/claude-opus-5-6-data-retention)
