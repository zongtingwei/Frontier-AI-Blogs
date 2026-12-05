---
article_id: a2cadac0f94d0864a5cd
source_content_hash: 55908021e696d74ae26f78507cdce96dba4bd4c2392feed9c211c22ceea7db7f
generated_at: '2026-11-26T01:46:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 55908021e696d74ae26f
source_anchor: Gemini Omni 1.2 Flash does not have meaningful new capabilities or
  material increases in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-26T01:46:52+00:00'
  source_content_hash: 55908021e696d74ae26f78507cdce96dba4bd4c2392feed9c211c22ceea7db7f
  reading_scope: full_text
---

# Gemini Omni 1.2 Flash 模型卡：对话式视频生成与编辑

报告介绍 Gemini Omni 1.2 Flash，一款基于 Gemini Omni Flash 的多模态视频生成与编辑模型。输入支持文本、图像、音频和视频文件，输出为带音频的高质量、高分辨率视频，可通过对话方式编辑视频，并声称能遵循简单和复杂指令、模拟真实世界物理。模型通过 Gemini App、Google AI Studio、YouTube、Google Flow、Vertex AI、Gemini API 等渠道分发。模型架构、训练数据、硬件、软件、已知局限、安全政策等信息均引用 Gemini Omni Flash 模型卡。安全方面采用预训练阶段的多样化合成字幕和后训练阶段的生产过滤器，输出带 SynthID 水印。其修改人物语音的能力目前被限制开放。前沿安全评估依托 Frontier Safety Framework 下对 Gemini 3.1 Pro 与 Gemini 3.7 Flash 的评测，二者未达到任何 Tracked 或 Critical Capability Levels（T/CCL），报告据此推断 Gemini Omni 1.2 Flash 也 unlikely 达到任何 T/CCL。

**阅读价值：**可了解该报告时点模型卡的输入输出规格、分发渠道、视频编辑语音改动的限制状态，以及前沿安全评估的间接推断逻辑和 SynthID 水印等缓解措施。

**证据与限制：**模型架构、训练数据、硬件、已知局限、可接受用途、安全评估方法均转引 Gemini Omni Flash 模型卡，本报告未给出独立细节。前沿安全结论基于对 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的评估外推，属推断而非对该模型本身能力的直接评测。报告未提供具体评测数值。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
