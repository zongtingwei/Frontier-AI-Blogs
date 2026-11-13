# 用于半监督文本分类的对抗训练方法

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-05-25

针对独热词表示等稀疏高维输入不适合直接施加细小扰动的问题，文章将对抗训练和虚拟对抗训练扩展到文本领域，改为扰动循环神经网络中的词嵌入。官方报告，该方法在多个半监督及纯监督基准任务上达到当时最佳结果；可视化和分析还显示词嵌入质量改善、训练时更不易过拟合，页面同时提供了代码链接。

### 用途

为将连续输入上的正则化方法迁移到离散文本提供具体路径，可作为文本分类中利用未标注数据和控制过拟合的研究参考。

### 证据与限制

摘要未列出数据集、指标、提升幅度或实验配置；当时最佳的表述限定于文中基准，不能直接推广到所有文本任务。

[原文](https://openai.com/index/adversarial-training-methods-for-semi-supervised-text-classification)
