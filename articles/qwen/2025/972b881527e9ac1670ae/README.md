# SAPO：面向大语言模型RL训练的软自适应策略优化方法

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-05

Qwen 团队提出 Soft Adaptive Policy Optimization（SAPO），用温度控制的平滑门控函数替代 GRPO/GSPO 的硬截断，对偏离策略的更新连续降权而非直接截断梯度。SAPO 在序列层面近似 GSPO 的连贯性，但只抑制少数 off-policy token 而不丢弃整条序列；并对负优势采用更高温度（τ_neg > τ_pos）以提升大词表模型训练稳定性。在 Qwen3-30B-A3B 数学推理控制实验和 Qwen3-VL 混合任务大规模 RL 训练中，博客报告 SAPO 在 AIME25、HMMT25、BeyondAIME、LiveCodeBench v6、ZebraLogic、MathVision 等基准上同算力预算下优于 GSPO 与 GRPO-R2，且无需路由重放。

### 用途

了解 LLM 强化学习中重要性比率方差导致训练不稳的问题，以及平滑门控、非对称温度等具体设计选择；对需要设计 RL 训练目标或复现对比实验的团队提供方法与消融参考。

### 证据与限制

结果为 Qwen 官方自报的特定模型（Qwen3-30B-A3B、Qwen3-VL）与基准上的对比，非独立复现；博客未给出具体数值，细节需查阅论文 arXiv:2511.20347；在其他架构或任务上的适用性未验证。

[原文](https://qwen.ai/blog?id=sapo)
