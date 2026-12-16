---
article_id: dc5450c2dba06b9aa61f
source_content_hash: 3be4c4e5a8b084ffd75cfc4bf83a5bb1fec7369bcac802e34376201cb951853e
generated_at: '2026-12-16T04:23:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3be4c4e5a8b084ffd75c
source_anchor: Unified Data Selection for LLM Reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:31+00:00'
  source_content_hash: 3be4c4e5a8b084ffd75cfc4bf83a5bb1fec7369bcac802e34376201cb951853e
  reading_scope: full_text
---

# High-Entropy Sum（HES）：面向 LLM 推理训练的统一数据选择度量

该报告提出 High-Entropy Sum（HES），一种无需训练的数据质量度量：对每条长思维链样本中熵值排名前 0.5%（或超过绝对阈值 τ=1.6）的高熵 token 求熵和，以刻画关键分叉点的累积复杂度。报告将 HES 应用于 SFT、RFT 和 RL 三种训练范式的数据选择。SFT 实验中，基于 Qwen3-8B-Base 和 Mixture-of-Thoughts 数据，训练 HES 排名前 20% 的样本平均准确率 31.34%，接近全量数据的 31.83%，而最低 HES 20% 子集仅 11.75%；剪除最低 20%（保留 80%）达 34.61%，超过全量。RFT 中 HES 选择在 per-query 和 global pool 两种设置下均优于随机选择；RL 中采用 Pos-High、Neg-Rand 非对称采样策略（只保留 HES 前 50% 的成功轨迹配随机负样本）平均准确率 19.26%，超过全 batch 的 18.34%。报告还验证了 0.6B 小模型可替代 8B 模型做数据筛选（30.20% vs 31.34%），且 HES 效果与样本长度无关，并对 Qwen3-4B、DeepSeek-R1-Distill-Qwen-7B、Llama-8B 等模型和数据集保持一致结论。报告自述局限包括：未验证 agentic planning 等任务，对不确定性均匀分布的开放式生成任务判别力可能下降，且 HES 目前为训练前静态分数。

**阅读价值：**可用于长思维链推理训练的数据筛选：在 SFT 中用 HES 剪除最低 20% 数据即可超过全量训练，且可用 0.6B 小模型做代理筛选，将大规模数据筛选的推理成本降低一个数量级；在 RFT/RL 中可零额外前向开销地在生成时同步计算 HES，用作训练免费的轨迹质量信号。

**证据与限制：**结果来自报告自报的实验，覆盖数学、代码、STEM 域（AIME、HMMT、GPQA-Diamond、LiveCodeBench 等基准）及 Qwen、DeepSeek-R1 蒸馏、Llama 系列模型；报告未探索 agentic planning 等其他推理任务，且对不确定性均匀分布的任务（如开放式生成）判别力可能减弱；HES 与样本质量的关联为实验观察，非因果关系；RL 实验仅用 1.5B 模型且受计算成本限制。

[原文](https://arxiv.org/pdf/2605.22389)
