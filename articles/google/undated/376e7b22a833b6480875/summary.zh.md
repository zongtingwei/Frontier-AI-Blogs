---
article_id: 376e7b22a833b6480875
source_content_hash: ff2da728211c7e695e98da44851802e4ff21dd6d5a38bc854ee5775f67447226
generated_at: '2026-11-16T15:49:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff2da728211c7e695e98
source_anchor: 'Gemini 3.1 Flash Live: Audio, images, video, and text with a token
  context'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:14+00:00'
  source_content_hash: ff2da728211c7e695e98da44851802e4ff21dd6d5a38bc854ee5775f67447226
  reading_scope: full_text
---

# Gemini 3.1 Flash Audio（Flash Live 与 TTS）模型卡要点

报告介绍 Gemini 3.1 Flash Audio，作为 Gemini 3.1 Flash 的原生音频输出能力，分为 Flash Live 与 Flash TTS 两个形态，模型基于 Gemini 3 Pro。Flash Live 接收音频、图像、视频和文本，上下文窗口最高 128K token，输出音频和文本，输出上限 64K token，用于低延迟实时语音和视频交互；Flash TTS 接收文本最高 16K token，输出音频上限 32K token，官方称其在控制力、表现力和音质方面有提升。发行渠道包括 Gemini App、Google AI Studio、Gemini API、NotebookLM、Vertex AI 等。安全性方面，报告称开展了持续的训练与开发评测、专家团队人工评测和发布前伦理安全审查，并依据 Google 安全政策防止生成有害内容；前沿安全评估引用 Gemini 3.1 Pro with Deep Think 未达到 Frontier Safety Framework 中关键能力水平（CCLs）的结论，据此推断能力更弱的 Flash Audio 也不太可能达到 CCLs。已知限制、可接受使用和风险缓解均指向 Gemini 3 Pro 模型卡。

**阅读价值：**帮助开发者快速了解 Flash Live 与 Flash TTS 的输入输出规格（128K/64K、16K/32K token）、发行渠道和适用场景，以及 Google 的安全评估框架与前沿安全结论的推断方式，便于选型和合规参考。

**证据与限制：**模型卡未给出训练数据、硬件、软件细节和具体基准评测数值，均转引 Gemini 3 Pro 模型卡和外部评测方法页面；前沿安全结论是从 Gemini 3.1 Pro 评估间接推断，非对该模型的直接评估；音频质量与表现力为官方自述，报告未附独立验证数据；报告发布于 2026 年 3 月，2026 年 4 月更新。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Audio-Model-Card.pdf)
