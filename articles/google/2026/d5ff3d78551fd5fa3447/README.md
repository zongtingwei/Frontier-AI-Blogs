# Lyria 4 模型卡：文本与音频驱动的音乐生成与编辑系统技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/f95af713c5c90d0eb6de470e3bb53c5f92b119c8a223897d4cde94e80a36b5e8.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-02-18

该报告介绍 Lyria 4，一个可从文本和音频提示合成并编辑高质量音乐的生成系统，输出音频（音乐）和文本（歌词）。架构采用潜在扩散（latent diffusion）应用于时序音频潜在表示，训练数据为带有不同详细程度文本标注的音频数据，经过去重、安全过滤和质量过滤等预处理，使用 Google TPU 以及 JAX 和 ML Pathways 训练。评测采用人工与自动评估结合的框架，与音乐专家合作测试模型对流派、情绪、乐器等概念在分布内外的表现，并与包括 Lyria 3.5 在内的多个模型对比。结果显示，相比 Lyria 3.5，Lyria 4 在整体偏好、音频保真度和连贯性上显著提升，人声幻觉和发音问题更少。报告发布于 2026 年 12 月，模型通过 Google Flow Music、Gemini App、Google AI Studio、Gemini API 及 Gemini for business（私人预览）分发。

### 用途

了解 Lyria 4 的模型架构、训练数据与硬件软件设置、评测维度（音质、连贯性、人声质量、音频保真度、提示遵循）以及已知使用限制，可作为接入该模型 API 或评估其输出质量边界的官方参考。

### 证据与限制

报告为官方自述，评测结果未给出具体数值；音频长度限制为 45 秒至约 5 分钟（默认输出最长 3 分钟），仅接受文本和音频输入；含人声的音频上传可能因地区和安全政策受限。前沿安全评估依赖 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的结果间接推断，未对 Lyria 4 单独完成 T/CCL 评测。缓解措施包括数据集过滤、SFT、人类与批评者反馈强化学习及 SynthID 水印等。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-4-Model-Card.pdf)
