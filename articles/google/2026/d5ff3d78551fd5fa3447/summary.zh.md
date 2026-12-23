---
article_id: d5ff3d78551fd5fa3447
source_content_hash: 35445a32f1e6751a14e4e7399ef487c3758f56f746b71a8de6866281f6a89dbb
generated_at: '2026-12-23T04:53:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 35445a32f1e6751a14e4
source_anchor: Lyria 4 improved significantly on overall preference, audio fidelity,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:53:00+00:00'
  source_content_hash: 35445a32f1e6751a14e4e7399ef487c3758f56f746b71a8de6866281f6a89dbb
  reading_scope: full_text
---

# Lyria 4 Model Card：音乐生成模型技术报告

报告介绍 Lyria 4，一个基于文本和音频提示生成并编辑高质量音频（音乐）的系统，输出音频与歌词文本，架构采用作用于时序音频潜变量的 latent diffusion。模型在音频数据上训练，数据配有不同细节程度的文本说明，并经去重、安全过滤和质量过滤处理；训练使用 Google TPU，软件栈为 JAX 和 ML Pathways。模型通过 Google Flow Music、Gemini App、Google AI Studio、Gemini API、Gemini for business（Private Preview）和 YouTube 渠道分发。评测采用人类与自动评测相结合的框架，与音乐专家合作测试模型在分布内和分布外提示下表现体裁、情绪、乐器等概念的能力，并与包括 Lyria 3.5 在内的多个模型对比，关注音乐质量与美感、连贯性、人声质量、音频保真度和提示遵循等维度。结果显示，相比 Lyria 3.5，Lyria 4 在整体偏好、音频保真度和连贯性上显著提升，人声幻觉和发音问题更少。已知限制包括：生成与编辑音频长度为 45 秒至约 5 分钟（默认最长 3 分钟）；仅接受文本和音频输入，不支持图像或视频；含人声的音频上传可能因地区和安全政策受限，包括对未成年人声音的限制。安全方面报告称开展了红队测试和伦理安全审查，缓解措施包括数据集过滤、监督微调、人类与评审反馈强化学习及 SynthID 水印；前沿安全评估基于 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的评测推断 Lyria 4 不太可能达到任何 T/CCL 级别。

**阅读价值：**了解该音乐生成模型的架构、输入输出、训练数据与硬件软件栈、分发渠道、评测方法与已知使用限制，可用于评估其适用场景（如 45 秒至约 5 分钟的音频生成与编辑）和安全合规要求。

**证据与限制：**报告由 Google 发布，评测结果为企业自报；与 Lyria 3.5 的对比基于人类与自动评测，未提供具体数值；前沿安全结论系由 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的评测间接推断，而非对 Lyria 4 的直接评测；模型卡可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
