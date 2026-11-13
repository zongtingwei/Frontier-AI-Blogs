---
article_id: 7ad561be51ffa64b50b1
source_content_hash: d85f9547d4c5cc7ef5800ca4a7dc18c2837fe2a3840ff2807b26f87e4d9c4583
generated_at: '2026-11-13T08:06:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c0beb5b492c308
source_anchor: First, helpful and harmful weights are scattered across the entire
  range of virtual weight magnitudes.
validation: schema, Chinese text, exact source anchor, source version
---

# 刻画微型语言模型中的干扰权重

研究将单层 Transformer 展开为词元、位置、特征和输出之间的虚拟权重，用 Fisher 有效性衡量其对输出的影响，用消融后的损失变化判断其有益或有害。实验发现，大权重未必承担有用计算，最有效的权重则主要有益；删除有效性最低的70%虚拟权重，测试损失仅增加约0.01 nats。尽管如此，展开后的模型仍保留大量有益连接，作者认为进一步获得稀疏、可解释的全局计算结构可能需要更好的表示基底。

**阅读价值：**为电路分析提供具体方法参考：结合输出影响与消融损失筛选连接，避免仅凭权重大小推断功能，并用剪枝后的测试损失检验保真度。

**证据与限制：**证据来自单个小型、无归一化的单层模型；部分指标包含近似，transcoder 重建误差被单独保留且未评分。有效性不能完全区分有益与有害连接，计算方法也难直接扩展至前沿模型；虚拟权重剪枝不等同于压缩原模型参数。

[原文](https://transformer-circuits.pub/2026/interference_effectiveness_helpfulness/index.html)
