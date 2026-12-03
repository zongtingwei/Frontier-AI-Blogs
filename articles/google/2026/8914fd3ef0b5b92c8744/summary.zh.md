---
article_id: 8914fd3ef0b5b92c8744
source_content_hash: 1027c2044a170b7999fab3970c9c6c25bb03371ca518bd1fb49f8c3783477faf
generated_at: '2026-12-03T01:52:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1027c2044a170b7999fa
source_anchor: cutting initial latency down to 0.39 seconds (from over a second
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:54+00:00'
  source_content_hash: 1027c2044a170b7999fab3970c9c6c25bb03371ca518bd1fb49f8c3783477faf
  reading_scope: full_text
---

# Google 发布 Gemini 4 Live 与 Gemini 4 Live Translate 实时语音模型

博客介绍 Gemini 4 Live 将首段音频延迟降至0.39秒，比 Gemini 3.8 Live 快3倍以上，高思考档下 Tau Voice v2 得分79.6%（前代为65.1%），并支持自定义声音复制与主动视频。Gemini 4 Live Translate 将翻译起始等待从3秒以上降至2秒以内，覆盖70多种语言，并新增自动回声消除。两款模型还在 AI Studio 与 Gemini Live API 提供超过2,000个预设语音，并在 Search Live、Google Translate、Google Meet 及智能眼镜等场景落地。

**阅读价值：**开发者可参考延迟、Tau Voice v2、S2S AutoMQM 等基准数据评估选型，并利用实时 API、主动视频与预设语音库构建语音代理或实时翻译应用；普通用户可了解 Google Translate、Meet 等产品中的落地功能。

**证据与限制：**延迟与质量数据为 Google 自报基准结果，部分竞品分数取自其各自论文或博客的公开报告，评测条件（如 ProactiveVideoQA 仅用 WEB 与 EGO 子集、覆盖82.7%轮次）存在范围限制；产品发布与可用性描述基于博客当时信息。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate)
