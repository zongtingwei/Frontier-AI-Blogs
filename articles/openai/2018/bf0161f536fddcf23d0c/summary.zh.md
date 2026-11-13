---
article_id: bf0161f536fddcf23d0c
source_content_hash: 17c583edc2c08f94a9f6196ecee252dcff1ebe82722900a4ea75da4af5f1e8aa
generated_at: '2026-11-13T08:35:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: we use Hutchinson's trace estimator to give a scalable unbiased estimate
  of the log-density.
validation: schema, Chinese text, exact source anchor, source version
---

# FFJORD：用于可扩展可逆生成模型的自由形式连续动力学

研究提出 FFJORD，用常微分方程描述连续时间的可逆变换，以雅可比矩阵的迹替代行列式计算，并通过 Hutchinson 迹估计器获得可扩展的无偏对数密度估计。该方法允许不受上述结构约束的神经网络，并支持单次前向采样；作者报告其在高维密度估计、图像生成和变分推断中，相较具有高效采样能力的精确似然方法达到当时领先水平。

**阅读价值：**为理解连续时间可逆生成模型，以及利用随机迹估计减少密度计算的结构限制提供方法入口。

**证据与限制：**给定内容仅为摘要，未提供数据集、指标数值或计算成本；领先结论限定于文中所述比较类别，无偏估计也不意味着单次估计没有误差。

[原文](https://openai.com/index/ffjord)
