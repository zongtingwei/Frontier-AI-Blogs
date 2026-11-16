# Lyria 3 模型卡：文本生成音乐系统技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/aaee77c7f6f1a01a49c272d3372ead8b4dba2009e472296863716be7044760d8.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-02-18

报告介绍 Lyria 3，一个根据文本提示合成高质量音乐音频并输出歌词文本的音乐生成系统，架构采用应用于时间音频潜在表示的 latent diffusion。训练数据为音频数据集，配以不同详细程度的文本标注，并经过去重、安全和质量过滤；训练使用 Google TPU、JAX 与 ML Pathways。评测框架与音乐专家合作开发，测试模型在分布内和分布外表现流派、情绪、乐器等概念的能力，并与包括 Lyria 2 在内的多个模型对比，维度涵盖音乐质量与美学、人声质量、音频保真度和提示遵循度。结果显示 Lyria 3 相比 Lyria 2 在音频保真度上显著提升，带歌词生成时对简单和复杂指令的遵循更准确。报告说明模型通过 Gemini App、Google Cloud/Vertex AI、YouTube 等渠道分发，并列出禁用场景与安全措施。

### 用途

开发者可通过模型卡了解 Lyria 3 的输入输出形态、架构、训练数据处理方式、可用分发渠道、禁用政策及安全缓解措施（如数据过滤、SFT、RLHF、SynthID 水印），便于接入 API 前评估用途合规性与已知限制。

### 证据与限制

报告未披露具体训练数据规模、模型参数量、训练日期细节及评测基准的具体数值结果；评测为 Google 自报的人工与自动评估对比，结果限于报告所述维度。模型卡覆盖 Lyria 3 及后续版本，且可能随更新而变化。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-Model-Card.pdf)
