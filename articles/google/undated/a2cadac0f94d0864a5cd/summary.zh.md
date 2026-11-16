---
article_id: a2cadac0f94d0864a5cd
source_content_hash: 73c42499f9b7fd359cd67d15b5bf680180e135f9425ca1fffa5793d26f16dc03
generated_at: '2026-11-16T15:47:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 73c42499f9b7fd359cd6
source_anchor: For now, we are restricting this capability and working to better understand
  how to safely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:51+00:00'
  source_content_hash: 73c42499f9b7fd359cd67d15b5bf680180e135f9425ca1fffa5793d26f16dc03
  reading_scope: full_text
---

# Gemini Omni Flash 模型卡：对话式视频生成与编辑模型技术报告

报告介绍 Gemini Omni Flash 及其 Gemini Omni 1.1 Flash 版本，该模型是基于 transformer 的原生多模态模型，接受文本、图像、音频和视频输入，输出带音频的高分辨率视频，支持通过对话编辑视频。训练数据包括音频、视频、图像和文本，视频数据配有不同详细程度的文字说明，并经过合规、安全和质量过滤及语义去重；训练使用 Google TPU，软件为 JAX 和 ML Pathways。报告称模型能遵循简单和复杂指令、模拟真实世界物理，并通过 Gemini App、YouTube、Google Flow 等渠道分发。安全方面采用训练中评估、人工与自动化红队测试及发布前伦理安全审查，后训练阶段部署生产过滤器并用 SynthID 数字水印标记生成内容。报告指出已知局限：编辑过程中难以保持完全一致、复杂运动场景生成和精确文本渲染仍是挑战。

**阅读价值：**帮助开发者了解该模型的输入输出规格、训练与安全评估流程、分发渠道和使用限制，用于评估其适用于视频生成与对话式编辑的场景，以及遵守 Google 生成式 AI 禁止使用政策的边界。

**证据与限制：**报告为官方自述，未提供量化评测结果或对比数据；修改人物语音的能力目前被限制开放；已知局限包括编辑一致性、复杂运动和文本渲染问题；模型卡可能随版本更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
