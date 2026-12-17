---
article_id: 9d4a7b03c9b0f4c71eb2
source_content_hash: c2caaf29615796046f0ff995eb64dfd423f82fc87ab82a27a4f398776ffe6e68
generated_at: '2026-12-17T05:51:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c2caaf29615796046f0f
source_anchor: simultaneously processes continuous streams of incoming audio and video
  while
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:51:17+00:00'
  source_content_hash: c2caaf29615796046f0ff995eb64dfd423f82fc87ab82a27a4f398776ffe6e68
  reading_scope: full_text
---

# Gemini Live Duplex 1 模型卡

报告介绍 Gemini Live Duplex 1，为 Gemini 模型家族带来实时全双工音频与视频对话能力：模型在说话的同时持续处理输入的音频和视频流，生成低延迟语音回复，支持自然重叠说话、主动倾听提示、无缝打断和实时视觉理解。模型主要基于 Gemini 3 Pro，并扩展了 Gemini 4 Hydrogen 的能力，训练数据、硬件和软件细节均参考这两个模型的模型卡。输入为连续音频和视频流，上下文窗口上限 64K token；输出为连续音频和文本，上限 64K token。模型于2026年12月发布，通过 Google AI Studio 和 Gemini API 分发。评测方面，官方引用针对 Gemini Live Duplex 1 的专门评测文档；前沿安全评估基于 Gemini 3.7 Flash 和 Gemini 4 Hydrogen 的结果，称二者均未达到任何受跟踪或关键能力等级（T/CCL），且该模型相比二者无有意义的新能力或显著性能提升，因此判断其不太可能达到任何 T/CCL。安全工作包括持续的训练/开发评测、专业团队人工评测和儿童安全评测，遵循 Google AI 原则及生成式 AI 政策。

**阅读价值：**帮助开发者在使用 AI Studio 或 Gemini API 接入该模型前了解其全双工音视频能力、64K token 输入输出规格、已知限制和前沿安全评估结论，为应用选型和风险评估提供官方依据。

**证据与限制：**报告主要基于 Gemini 3 Pro，训练数据、硬件、软件及可接受使用等细节需参阅 Gemini 3 Pro 与 Gemini 4 Hydrogen 模型卡；前沿安全评估间接依赖 Gemini 3.7 Flash 和 Gemini 4 Hydrogen 的评测结果，未对该模型单独测试。模型主要针对英语优化，其他语言的表现、一致性和语音质量可能有差异；知识截止日期为2025年1月；模型可能存在幻觉、越狱风险缓解仍在持续改进，偶有响应缓慢或超时问题，扩展能力下可能消耗更多 token。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Live-Duplex-1-Model-Card.pdf)
