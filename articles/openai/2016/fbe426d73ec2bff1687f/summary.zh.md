---
article_id: fbe426d73ec2bff1687f
source_content_hash: 6b81b270e4a25b672de882674da1b214ac8275d2306abd062bc61da2f0fbd005
generated_at: '2026-11-13T07:54:22+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 967947ca397350
source_anchor: applying perturbations to the word embeddings in a recurrent neural
  network rather than to the original input
validation: schema, Chinese text, exact source anchor, source version
---

# 用于半监督文本分类的对抗训练方法

针对独热词表示等稀疏高维输入不适合直接施加细小扰动的问题，文章将对抗训练和虚拟对抗训练扩展到文本领域，改为扰动循环神经网络中的词嵌入。官方报告，该方法在多个半监督及纯监督基准任务上达到当时最佳结果；可视化和分析还显示词嵌入质量改善、训练时更不易过拟合，页面同时提供了代码链接。

**阅读价值：**为将连续输入上的正则化方法迁移到离散文本提供具体路径，可作为文本分类中利用未标注数据和控制过拟合的研究参考。

**证据与限制：**摘要未列出数据集、指标、提升幅度或实验配置；当时最佳的表述限定于文中基准，不能直接推广到所有文本任务。

[原文](https://openai.com/index/adversarial-training-methods-for-semi-supervised-text-classification)
