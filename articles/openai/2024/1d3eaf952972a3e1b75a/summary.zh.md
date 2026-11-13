---
article_id: 1d3eaf952972a3e1b75a
source_content_hash: 216a59b364a0deeee1b8faf88b341d805fbdf88b578b6f040ba9506a478d837c
generated_at: '2026-11-13T15:08:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 216a59b364a0deeee1b8
source_anchor: we train a 16 million latent autoencoder on GPT-4 activations for 40
  billion tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:25+00:00'
  source_content_hash: 216a59b364a0deeee1b8faf88b341d805fbdf88b578b6f040ba9506a478d837c
---

# 稀疏自编码器的规模化训练与评测方法报告

该报告提出一种可靠训练超宽、超稀疏自编码器（SAE）的方法，用于从语言模型残差流激活中无监督提取可解释特征。方法核心包括：用 TopK 激活函数直接控制稀疏度 k，替代 L1 惩罚，避免激活收缩并改善重构-稀疏权衡前沿；通过解码器转置初始化编码器和辅助损失 AuxK（用 top-512 死潜元建模重构误差）防止死潜元，无缓解时死潜元可达 90%，而最大自编码器仅 7% 死潜元。报告在 GPT-2 small 及 GPT-4 系列残差流上系统研究缩放律：MSE 随潜元数 n 和活跃潜元 k 服从联合幂律，收敛所需 token 数约随 n^0.6–0.65 增长；更大的被分析模型需要更大自编码器才能达到相同 MSE。报告还提出四类质量评测指标：下游损失（以等效预训练计算量衡量）、探针损失（用 61 个二分类数据集检测已知特征恢复）、N2G 解释的精确率/召回率、消融对下游 logit 影响的稀疏度，这些指标总体随自编码器规模增大而改善。报告最后在 GPT-4 激活上训练了 1600 万潜元自编码器（400 亿 token），并开源代码、GPT-2 small 自编码器套件和特征可视化工具。

**阅读价值：**为稀疏自编码器研究提供了可复用的训练配方（TopK + AuxK + 初始化方案）、明确的缩放律参数和多种质量评测指标，可用于指导大模型可解释性研究中 SAE 的规模选择与超参数设置；开源代码和可视化工具可直接用于 GPT-2 small 特征探索。

**证据与限制：**TopK 强制每个 token 使用恰好 k 个潜元，k 接近 d_model 时出现密集潜元解、缩放律失效，指标趋势也在此区间破坏；实验固定使用 64 token 上下文长度，可能不足以展现 GPT-4 最有趣的行为；探针指标依赖关于自然特征种类的强假设且噪声较大；N2G 解释方法只能捕捉简单模式；GPT-4 自编码器的大量随机激活仍不够单语义；16M 自编码器因计算限制未训练到收敛，未纳入一致的 L(N) 系列。

[原文](https://arxiv.org/pdf/2406.04093)
