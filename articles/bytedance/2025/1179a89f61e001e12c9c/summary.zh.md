---
article_id: 1179a89f61e001e12c9c
source_content_hash: 6c18738bcac93b8fd04f2e7053856171e94a0410fd9f37e49ecad65cbc3ca9ab
generated_at: '2026-12-16T04:24:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6c18738bcac93b8fd04f
source_anchor: the largest UltraMem we train has 20 million memory slots
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:16+00:00'
  source_content_hash: 6c18738bcac93b8fd04f2e7053856171e94a0410fd9f37e49ecad65cbc3ca9ab
  reading_scope: full_text
---

# UltraMem 超稀疏记忆网络技术报告

这份发表于 ICLR 2025 的报告介绍 UltraMem，一种在 PKM（Product Key Memory）基础上构建的大规模超稀疏记忆层架构，用于在不增加推理内存访问成本的前提下扩展语言模型参数。改进包括：移除 Softmax、拆分大记忆层并跨 Transformer 层放置、Tucker 分解查询-键检索（TDQKR）、隐式值扩展（IVE）、多核打分（MCS）、query/key LayerNorm、改进初始化及 value 学习率衰减等。基于 RedPajama 1 万亿 token 训练，以细粒度 MoE 和 PKM 为基线在 151M、680M、1.6B 等规模对比评测。结果显示：稀疏参数为 dense 十二倍的 UltraMem-1.6B-x12 验证损失 2.24，优于同参数同计算量的 MoE（2.30）与 PKM（2.34），并可匹配 6.5B dense 模型；推理方面，batch size 64 时比同参数同计算的 MoE 最快可达约 6 倍，速度接近同等计算量的 dense 模型；最大训练了 2000 万记忆槽，稀疏参数指数增长时推理时间几乎不变。消融实验表明 value 学习率衰减与 half vdim+proj（验证损失各降 0.022）贡献最大，IVE（0.017）次之。报告还在 Megatron 框架下给出记忆表的数维/维度切分等并行训练方案。

**阅读价值：**可用于了解 MoE 之外以稀疏记忆层扩展模型参数的架构路线，其消融实验和并行切分分析对设计大规模稀疏模块及推理优化有直接参考价值；文中的推理速度与内存访问对比数据可帮助评估部署场景下的架构选择。

**证据与限制：**实验限于报告所述模型规模（最大约 21B 稀疏参数、2000 万记忆槽）和 RedPajama/C4 等评测设置，结论外推到更大规模或十亿级记忆槽尚未验证；推理速度数据基于 A100-SXM-80GB 特定配置（解码序列长度 1、key/value cache 2048），依赖具体硬件与 batch size；扩展能力为训练损失与基准表现推断，属参考价值而非普遍规律。

[原文](https://arxiv.org/pdf/2411.12364)
