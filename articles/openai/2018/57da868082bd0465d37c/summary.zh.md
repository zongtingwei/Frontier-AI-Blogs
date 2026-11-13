---
article_id: 57da868082bd0465d37c
source_content_hash: 30dd56658a05ac58badafb87e683d5309c981a1ebfc58d3372884ea7fea1d7f2
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: This metric, which we call mini-batch energy distance, combines optimal
  transport in primal form
validation: schema, Chinese text, exact source anchor, source version
---

# 利用最优传输改进 GAN

摘要介绍 OT-GAN，通过最小化生成分布与数据分布之间的“小批量能量距离”训练生成模型。该距离结合原始形式的最优传输与对抗学习特征空间中的能量距离，提供无偏的小批量梯度；作者报告其在大批量训练时较稳定，并在若干图像生成基准上达到当时领先水平。

**阅读价值：**为研究生成模型的分布距离、梯度估计和训练稳定性提供方法线索。

**证据与限制：**页面未列出具体数据集、评价指标或实验数值；稳定性结论明确关联大批量训练条件，不能据此推断小批量下表现或计算效率。

[原文](https://openai.com/index/improving-gans-using-optimal-transport)
