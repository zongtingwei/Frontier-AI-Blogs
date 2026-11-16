---
article_id: 25b6d528db2cd390db16
source_content_hash: 246b23ef1c5ce8c137271f5ca96ffaa6a4d74aadeb77d5897fbdc2ed1c08fb75
generated_at: '2026-11-16T11:21:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 246b23ef1c5ce8c13727
source_anchor: Internal evaluations show that using both tools together results in
  a significant improvement in response quality
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:49+00:00'
  source_content_hash: 246b23ef1c5ce8c137271f5ca96ffaa6a4d74aadeb77d5897fbdc2ed1c08fb75
  reading_scope: full_text
---

# Gemini API 引入 Google Maps 地点数据支撑回答

博客宣布 Gemini API 的 Google Maps 工具正式推出，将 Gemini 推理与超过2.5亿个地点的数据结合，用于行程规划、本地推荐及地点问答。开发者可在请求中启用工具并提供经纬度，获取来源信息，还可利用返回的上下文令牌展示交互式地图组件；同一请求也能结合 Google Search，官方内部评估称两者合用比单独使用任一工具显著改善回答质量。

**阅读价值：**提供位置感知应用的接入示例，说明如何组合地图中的地址、营业时间和评价与网页中的活动及新闻信息。

**证据与限制：**质量提升来自官方内部评估，未披露评测集、指标或提升幅度；地点回答可能引用用户评论，原文未提供各类应用场景的准确率或完整模型与价格清单。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/grounding-google-maps-gemini-api)
