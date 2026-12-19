---
article_id: ef935fda21318cae55da
source_content_hash: 18690ea588acb378437f9bcd535d73969a1dec593ff049ba2a626820e4e6dd3b
generated_at: '2026-12-19T06:32:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 18690ea588acb378437f
source_anchor: outperforming existing solutions in accuracy and reliability—especially
  in challenging scenarios involving accents, noisy environments, and varying speech
  speeds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:38+00:00'
  source_content_hash: 18690ea588acb378437f9bcd535d73969a1dec593ff049ba2a626820e4e6dd3b
  reading_scope: full_text
---

# OpenAI 发布新一代 API 音频模型：gpt-4o-transcribe 语音转文本与 gpt-4o-mini-tts 文本转语音

博客介绍 OpenAI 在 API 中推出新一代音频模型，包括语音转文本模型 gpt-4o-transcribe 与 gpt-4o-mini-transcribe，以及文本转语音模型 gpt-4o-mini-tts。新语音转文本模型在包括 FLEURS（覆盖100多种语言）在内的多个基准上词错率（WER）低于 Whisper v2 和 v3，在口音、噪音环境和语速变化等场景下表现更可靠；改进来自强化学习、蒸馏方法和高质量音频数据集的中期训练。gpt-4o-mini-tts 首次支持用指令控制说话方式，例如'像有同情心的客服那样说话'，但仅限人工预设音色。

**阅读价值：**开发者可据此了解各模型的定位与选型：需要高准确度转写（客服呼叫中心、会议记录）可用 gpt-4o-transcribe，需要低成本可考虑 mini 版本；需要可控语气与风格的语音输出可用 gpt-4o-mini-tts；构建语音代理可结合 Agents SDK 集成，低延迟语音到语音体验则官方当时推荐 Realtime API。

**证据与限制：**本摘要基于博客发布时的官方报告，WER 等评测结果为 OpenAI 自报的基准测试数据，非第三方独立验证；模型能力、API 可用性与定价随时间可能变化（博客已于2025年8月更新 Realtime API 正式可用）；博客未给出具体 WER 数值，也未说明自定义音色已开放，仅表示为未来计划。

[原文](https://openai.com/index/introducing-our-next-generation-audio-models)
