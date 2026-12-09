---
article_id: 8914fd3ef0b5b92c8744
source_content_hash: ebccb518d261e436ca08869af28de13d1626d1ed6ab3f1c78ec366c9b654c017
generated_at: '2026-12-09T00:48:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ebccb518d261e436ca08
source_anchor: cutting initial latency down to 0.39 seconds (from over a second in
  our previous generation)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:52+00:00'
  source_content_hash: ebccb518d261e436ca08869af28de13d1626d1ed6ab3f1c78ec366c9b654c017
  reading_scope: full_text
---

# Gemini 4 Live 与 Gemini 4 Live Translate 发布：更低延迟的实时语音对话与翻译

博客介绍 Gemini 4 Live 和 Gemini 4 Live Translate 两个实时音频模型。Gemini 4 Live 将首段音频延迟从上一代超过 1 秒降至 0.39 秒，速度提升 3 倍以上，高思考档位下 Tau Voice v2 得分从 65.1% 升至 79.6%，并新增自定义声音复刻、主动视频与实时视觉响应；Gemini 4 Live Translate 将起始翻译等待时间从超过 3 秒缩短至 2 秒以内，覆盖超过 70 种语言并改进回声抑制。两个模型还在 Google AI Studio 和 Gemini Live API 提供 2,000 多个预设声音，并逐步接入 Gemini 应用、Search Live、Antigravity、Google Translate、Google Meet 及内置 Gemini 的智能眼镜。

**阅读价值：**开发者可了解两个模型在延迟、推理和翻译质量上的具体改进及可用渠道，用于构建语音代理或实时翻译功能；博客还列出 AI Studio 中的主动视频开关、Tier 3 项目自定义声音复刻等 API 能力和各端落地场景。

**证据与限制：**性能数据（Tau Voice v2、翻译基准等）为谷歌自报的自动化评测结果，翻译基准基于 FLORAS、ACL 60/60 和 MCIF 共 1,500 段、12 个语言对，主动视频基准仅覆盖 ProactiveVideoQA 的部分子集；企业版功能当时尚未上线，实际表现需以独立验证为准。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate)
