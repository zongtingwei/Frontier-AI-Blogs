---
article_id: f5607d7249ff844eff02
source_content_hash: 8a7e7115568ffca149ad9070220df59a97b13580a7ff741a096c4723e4ba7151
generated_at: '2026-11-13T15:08:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8a7e7115568ffca149ad
source_anchor: than pruning dense models of comparable pretraining loss
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:01+00:00'
  source_content_hash: 8a7e7115568ffca149ad9070220df59a97b13580a7ff741a096c4723e4ba7151
---

# Weight-sparse transformers 技术报告：权重稀疏 Transformer 具有可解释电路

报告提出一种机制可解释性新范式：训练 L0 权重稀疏的 GPT-2 风格 Transformer（最稀疏模型约千分之一权重非零，另加 1/4 激活稀疏），在 Python 代码上预训练，并对 20 个手工设计的简单 Python 二元预测任务（如单/双引号闭合、列表嵌套深度计数）用基于 Heaviside 掩码的结构化剪枝方法提取最小电路，被删节点以预训练分布均值消融。关键结果：同等预训练损失下，稀疏模型剪出的电路比稠密模型约小 16 倍；增大模型总参数量可改善能力-可解释性 Pareto 前沿，而降低 L0 在固定参数量下以能力换可解释性。作者手工解读了字符串闭合、括号计数、变量类型跟踪三个电路，节点常对应“引号检测器”“嵌套深度”等概念，并用均值消融验证电路的必要性与充分性；基于电路理解还构造出“上下文稀释”等对抗攻击，且可迁移到同等能力的稠密模型。报告还展示初步结果：通过每子层训练桥梁（bridge，稀疏自编码器式映射），可训练与已有稠密模型计算耦合的稀疏模型，将稀疏电路中的节点扰动经桥梁映射为稠密模型的可解释干预（如改写引号类型表示）。已开源模型权重、剪枝电路与可视化代码。

**阅读价值：**可用于了解如何用权重稀疏训练加结构化剪枝得到粒度细、可验证的电路，作为机制可解释性研究的方法参考；其任务套件、剪枝算法（含 CARBS 调参细节）、桥梁干预方法和开源代码可直接复用于电路提取与可视化实验；对括号计数等电路的对抗攻击分析示范了如何用电路理解预测模型失效模式。

**证据与限制：**稀疏模型训练与推理计算开销比同等能力稠密模型高 100–1000 倍，无法达到前沿能力；结果限于小规模模型（数千万非零参数以内）和 20 个简单手工任务，能否扩展到更大模型与复杂行为尚不确定；电路并非全单义，桥接稠密模型仅是初步结果；均值消融不完全满足因果清洗（causal scrubbing）标准的忠实性；电路大小只是可解释性的代理指标。

[原文](https://arxiv.org/pdf/2511.13653)
