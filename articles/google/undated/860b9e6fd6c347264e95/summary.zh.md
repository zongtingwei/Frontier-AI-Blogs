---
article_id: 860b9e6fd6c347264e95
source_content_hash: 19aee851a8f22dcff63d73d2c916d55573d4664ed162d4e701f0afb5dd9d1955
generated_at: '2026-11-16T15:48:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 19aee851a8f22dcff63d
source_anchor: 'Overall,

  Gemini 3.1 Flash-Lite outperforms Gemini 2.5 Flash-Lite across both safety and tone,
  while keeping

  unjustified refusals low.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:16+00:00'
  source_content_hash: 19aee851a8f22dcff63d73d2c916d55573d4664ed162d4e701f0afb5dd9d1955
  reading_scope: full_text
---

# Gemini 3.1 Flash-Lite 模型卡：轻量多模态推理模型的技术报告

报告介绍 Gemini 3.1 Flash-Lite，为 Gemini 3 系列中基于 Gemini 3 Pro 的低成本、快速、原生多模态推理模型，面向高吞吐、低延迟任务（如翻译与分类）。输入支持文本、图像、音频、视频，上下文窗口最高 1M token，输出为文本、64K token；训练使用 Google TPU、JAX 和 ML Pathways，训练数据与架构细节参见 Gemini 3 Pro 模型卡。模型通过 Google Cloud/Vertex AI、AI Studio、Gemini API、Gemini App 及 Google Search AI Overviews 分发。评测覆盖速度、推理、多模态、事实性、工具使用、多语言、编码与长上下文（结果截至 2026 年 3 月，具体数值见官方评测方法页面）。内部自动化安全评测（相对 Gemini 2.5 Flash-Lite 的绝对百分比变化）显示：Text to Text Safety -1.18%、Multilingual Safety -1.84%、Image to Text Safety -21.7%、Tone +14.59%、Unjustified-refusals -14.41%；人工复核认为多数下降为误报或不严重。人工红队方面，儿童安全达到发布阈值，未发现严重问题。前沿安全评估依赖 Gemini 3.1 Pro（Deep Think 模式）的结论，认为本模型不太可能达到任何 Critical Capability Levels（CCL）。

**阅读价值：**帮助开发者了解该模型在 Gemini 3 系列中的定位、输入输出规格（1M 上下文/64K 输出）、分发渠道和适用场景，以及其安全评测基线；适合作为选用轻量级模型或撰写合规与安全评估文档时的依据。

**证据与限制：**报告为官方模型卡（更新于 2026 年 5 月），训练数据、架构与已知局限均指向 Gemini 3 Pro 模型卡而非本文；基准测试具体分数未在正文给出，需查阅官方评测方法页面；安全评测为自动化评测而非人工评估或红队测试，且使用改进后的评测方法，与以往模型卡结果不直接可比；前沿安全结论基于对 Gemini 3.1 Pro 的评估推断而来。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Lite-Model-Card.pdf)
