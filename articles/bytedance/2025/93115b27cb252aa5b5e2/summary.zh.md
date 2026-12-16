---
article_id: 93115b27cb252aa5b5e2
source_content_hash: 45bc9e2a4dfb76fa58eb5b18cf0c3d2131549575ca31d4e3f2ad5799076b9283
generated_at: '2026-12-16T04:23:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 45bc9e2a4dfb76fa58eb
source_anchor: dynamically adjusts sparse attention patterns and computational budget
  in real-time to meet the specific
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:53+00:00'
  source_content_hash: 45bc9e2a4dfb76fa58eb5b18cf0c3d2131549575ca31d4e3f2ad5799076b9283
  reading_scope: full_text
---

# FlexPrefill：面向长序列推理的上下文感知动态稀疏注意力机制报告

这是ICLR 2025会议论文FlexPrefill的技术报告，针对LLM长序列推理prefill阶段注意力计算量随提示长度平方增长的问题，提出无需训练的动态稀疏注意力方法。报告包含两个核心组件：(1) Query-Aware稀疏模式判定：用块级池化估计注意力分布，通过Jensen-Shannon散度与阈值τ（实验中设0.1）比较，自适应决定注意力头采用Query-Aware模式还是回退到Vertical-Slash结构化模式；(2) 基于累积注意力的索引选择：按注意力分数累积和达到阈值γ（Yi和Qwen设0.9，其他模型设0.95）动态选取query-key索引块，为每个注意力头实时分配计算预算。基于FlashAttention和Triton实现，block_size=128。在LLaMA-3.1-8B、GLM-4-9B-Chat、Yi-9B-200K、Qwen2-7B上用RULER和InfiniteBench评测，RULER上LLaMA平均分89.18（全注意力88.70）、Qwen 70.75（全注意力68.83），StreamingLLM在长上下文性能大幅退化；InfiniteBench上多数任务接近全注意力。消融显示动态预算优于固定预算，τ过大或缺少最小1024 token预算限制会降低性能。附录取对偶性论证累积注意力目标的最优性，延迟测试表明γ=0.9时LLaMA 128k加速3.49倍。

**阅读价值：**用于了解训练无关的动态稀疏注意力prefill加速方案的设计原理与实现细节：JSD模式判定的具体算法、γ阈值对速度-精度权衡的影响（γ=0.6至0.97的完整数据表）、延迟分解分析及最小/最大预算消融，可为长上下文推理优化选型和复现提供依据。

**证据与限制：**评测限于4个7B-9B规模模型、RULER和InfiniteBench两个基准及单张A100环境，报告自述吞吐加速比数据来自其图示；方法仅作用于prefill阶段，解码阶段仍用稠密计算；部分模型（如Yi）上稀疏方法分数略低于全注意力，Qwen 128k下绝对分数仍明显偏低；γ降低可进一步提速但性能下降，属于作者自报的权衡结果。

[原文](https://arxiv.org/pdf/2502.20766)
