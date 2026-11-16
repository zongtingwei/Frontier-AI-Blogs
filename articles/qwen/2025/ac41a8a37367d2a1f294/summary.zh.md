---
article_id: ac41a8a37367d2a1f294
source_content_hash: 5a5600e470bcefe6b44a635c5898e336d7a5d9a77d3ee5679fcfd677297d1073
generated_at: '2026-11-16T15:42:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5a5600e470bcefe6b44a
source_anchor: replaces hard clipping with a smooth, temperature-controlled gate that
  adaptively atten-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:57+00:00'
  source_content_hash: 5a5600e470bcefe6b44a635c5898e336d7a5d9a77d3ee5679fcfd677297d1073
  reading_scope: full_text
---

# SAPO：用温度控制软门控替代硬剪切的策略优化报告

该报告来自 Qwen 团队，提出 Soft Adaptive Policy Optimization（SAPO），一种用于大语言模型 RL 训练的策略梯度方法。它用温度控制的 sigmoid 软门控替代 GRPO/GSPO 中的硬剪切，形成连续信任区域：token 重要性比率接近 1 时保留梯度，偏离时平滑衰减而非截断；并采用非对称温度（τneg > τpos）使负 token 梯度更快衰减，以抑制大词表下负梯度扩散引起的不稳定。理论上，在小步长和序列内 log-ratio 低分散假设下，token 级门控可收敛为 GSPO 式的序列级软门控（误差有上界 τ²/4·Var）；经验统计（基于 Qwen3-30B-A3B 与 Qwen3-4B 冷启动检查点，超过 10⁵ 序列、10⁹ token）显示这些假设在多数情况下成立，序列 log-ratio 方差通常低于 0.02。受控实验中，从 Qwen3-30B-A3B-Base 微调的冷启动模型在 AIME25、HMMT25、BeyondAIME 上，SAPO（τpos=1.0，τneg=1.05）相比 GSPO 和 GRPO-R2 训练更稳定、Pass@1 更高，且后两者出现早期训练崩溃而 SAPO 未依赖 routing replay；温度消融显示 τneg=1.05 时最稳定、τneg=0.95 时最不稳定。在 Qwen3-VL-30B-A3B 大规模训练中，SAPO 在 AIME25、LiveCodeBench v6、ZebraLogic、MathVision 等基准的聚合验证分数上同等算力下优于两个基线，并跨 MoE 与稠密架构、不同模型规模保持一致增益。

**阅读价值：**为 LLM 强化学习训练提供了一种介于 token 级（GRPO）与序列级（GSPO）之间的替代算法设计，含完整的目标函数、梯度形式和超参数（τpos=1.0、τneg=1.05）可复现细节；其软门控与非对称温度的消融分析可作为设计 RL 优化算法时处理 off-policy token 与负梯度不稳定问题的参考。

**证据与限制：**结果基于 Qwen 系列模型（Qwen3-30B-A3B、Qwen3-4B、Qwen3-VL-30B-A3B）的冷启动 RL 训练，评测集中于数学推理（AIME25、HMMT25、BeyondAIME）及 Qwen3-VL 的四项基准；比较仅在同等训练预算下进行，序列级收敛性依赖小步长与低分散两个经验性假设，在 MoE 模型上方差分布更宽。报告未给出各基准上三种算法的最终分数明细数值，也未评估其他模型族或任务领域，结论外推需谨慎。

[原文](https://arxiv.org/pdf/2511.20347)
