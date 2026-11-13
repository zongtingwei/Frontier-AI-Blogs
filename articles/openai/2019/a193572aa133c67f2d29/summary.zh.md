---
article_id: a193572aa133c67f2d29
source_content_hash: 402338779a5cb0ddc1de84f37908a4f89072ae8d918b1ac97808da10c5890033
generated_at: '2026-11-13T08:35:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: To generate samples from EBMs, we use an iterative refinement process
  based on
validation: schema, Chinese text, exact source anchor, source version
---

# 能量模型的隐式生成与泛化方法

文章介绍通过 Langevin 动力学迭代优化样本的能量模型，无需显式生成网络，并可通过增加生成时的计算改善样本质量。官方报告了图像生成、补全、类别转换和机器人动力学轨迹生成的实验，以及分布外数据和对抗扰动评测中的优势；将两个能量模型组合后生成未共同见过的形状大小与位置组合，则被列为组合能力的初步证据。

**阅读价值：**为研究生成时计算预算、能量函数组合和多种可能未来的建模提供方法参考。

**证据与限制：**真实分布采样的论述依赖无限时间极限，有限步采样不能直接获得同等保证；组合性证据仍属初步结果，机器人部分是轨迹生成实验，未报告实体部署验证。

[原文](https://openai.com/index/energy-based-models)
