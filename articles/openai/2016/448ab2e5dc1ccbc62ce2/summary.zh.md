---
article_id: 448ab2e5dc1ccbc62ce2
source_content_hash: e72e7aec935b70369445083b713203e4a486ae30a8b8973fce8d6c231e27dfbf
generated_at: '2026-11-13T08:37:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: We propose to use Annealed Importance Sampling for evaluating log-likelihoods
  for decoder-based models
validation: schema, Chinese text, exact source anchor, source version
---

# 基于解码器的生成模型的定量分析

文章摘要指出，变分自编码器、生成对抗网络等模型虽然能产生逼真样本，但对数似然难以估计，仅凭样本外观判断可能产生误导。作者提出用退火重要性采样评估基于解码器模型的对数似然，并通过双向蒙特卡洛方法验证估计准确性。研究据此分析模型表现、既有估计器的有效性、过拟合程度及遗漏数据分布重要模式的情况，同时提供评测代码链接。

**阅读价值：**为生成模型评测提供超越样本展示的定量思路，帮助研究者区分生成外观、概率估计可靠性及数据分布覆盖程度。

**证据与限制：**所给内容只有摘要，未列出具体模型比较结果、估计误差或计算成本，不能据此判断某类生成模型总体更优。

[原文](https://openai.com/index/on-the-quantitative-analysis-of-decoder-based-generative-models)
