# Lyria 3.5 音乐生成模型技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/f384089931616399b100493943d436413af7d24013ec1ac40ecccec7d2d8565a.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-02-18

报告介绍 Lyria 3.5，一个根据文本提示生成音乐音频和歌词的模型，采用潜扩散（latent diffusion）方法作用于时间音频潜变量。训练数据为带不同详细程度文本标注的音频数据，经过去重、安全和质量过滤等预处理；训练使用 Google TPU、JAX 和 ML Pathways。模型经人工与自动评测，与音乐专家合作建立评测框架，测试对流派、情绪、乐器等概念在分布内外的表征能力，并与包括 Lyria 2 在内的多个模型对比。结果显示，相比 Lyria 2，Lyria 3.5 在音频保真度上显著提升，带歌词生成时对简单和复杂指令的遵循更准确。模型通过 Google Flow Music 及 API 分发，受 Google 生成式 AI 禁止使用政策约束。安全方面进行了红队测试、伦理安全审查，缓解措施包括数据集过滤、监督微调、基于人类和评论家反馈的强化学习以及 SynthID 水印等产品级防护。

### 用途

了解 Lyria 3.5 的架构、训练数据处理、硬件软件栈、评测维度（音乐质量、人声质量、音频保真度、提示遵循）与安全缓解措施，可用于评估将其用于多流派音乐生成的适用性和合规边界。

### 证据与限制

报告未提供具体评测数值、基准细节或数据规模；结果为 Google 自报的对比结论（相对 Lyria 2），未含第三方验证；训练数据构成仅描述为音频数据，未披露来源细节；模型可用性取决于发布时的分发渠道和服务条款。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-5-Model-Card.pdf)
