---
article_id: 9064eeaa92333f0da5fb
source_content_hash: 7f75e0f0e37bb768245e0c66f9d7134de3ea255a65942cae24cfe045a41a609b
generated_at: '2026-11-16T11:06:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7f75e0f0e37bb768245e
source_anchor: GenCast was more accurate than ENS on 97.2% of these targets, and on
  99.8% at lead times
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  source_content_hash: 7f75e0f0e37bb768245e0c66f9d7134de3ea255a65942cae24cfe045a41a609b
  reading_scope: full_text
---

# GenCast：达到业界领先精度的 AI 集合天气预报模型

博客介绍发表于 Nature 的 GenCast，一个 0.25° 分辨率的扩散模型集合预报系统，基于 ECMWF ERA 40 年历史数据训练，可提供未来 15 天、每次 50 个以上可能天气轨迹的预测。在 2019 年数据上测试，GenCast 在 1320 个评估组合中的 97.2% 上优于 ECMWF 的 ENS，36 小时以上预报时效上达 99.8%；单块 TPU v5 只需 8 分钟生成一个 15 天预报。它在极端高温、大风和热带气旋路径预测上也持续优于 ENS，并在全球风电场发电量预测的概念验证实验中更准确。

**阅读价值：**了解概率集合预报的意义、GenCast 相对 ENS 的量化优势、8 分钟生成 15 天预报的计算效率对比，以及模型代码与权重已开源、可用于天气与气候研究。

**证据与限制：**评估基于 2018 年前数据训练、2019 年数据测试的历史数据；风能结果是概念验证实验；传统物理模型仍提供训练数据和初始条件，二者互补；官方预报决策仍依赖各气象机构。

[原文](https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy)
