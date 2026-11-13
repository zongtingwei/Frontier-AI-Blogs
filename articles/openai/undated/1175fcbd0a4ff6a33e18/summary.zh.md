---
article_id: 1175fcbd0a4ff6a33e18
source_content_hash: c735a195a5ff11c726126140a3a33694eed77a976c33c92ec717d333807a0821
generated_at: '2026-11-13T15:11:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c735a195a5ff11c72612
source_anchor: we train a 16 million latent autoencoder on GPT-4 activations for 40
  billion tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:10+00:00'
  source_content_hash: c735a195a5ff11c726126140a3a33694eed77a976c33c92ec717d333807a0821
---

# OpenAI 报告：稀疏自编码器的缩放与评测（TopK 方法及 GPT-4 上的 1600 万 latent 训练）

报告提出用 TopK（k-sparse）激活函数替代 L1 惩罚来直接控制稀疏度，简化调参并改善重构-稀疏权衡；同时通过编码器-解码器转置初始化和辅助损失 AuxK 来防止死 latent（无缓解时死 latent 比例可高达 90%，最大 1600 万 latent 自编码器仅 7% 死亡）。报告在 GPT-2 small 和 GPT-4 系列模型的残差流上系统研究缩放规律：收敛损失 L(N) 随 latent 数幂律下降，并拟合出关于 latent 数 n 与稀疏度 k 的联合缩放律；更大.subject 模型需更大自编码器才能达到相同 MSE。报告还引入四类特征质量评测指标（downstream loss、probe loss、N2G 解释的 precision/recall、消融影响的稀疏度），并显示这些指标总体随自编码器规模改善。作为可扩展性演示，团队在 GPT-4 激活上训练了 1600 万 latent、约 40B token 的自编码器，替换残差流后对应下游损失约为 GPT-4 预训练计算量的 10%；零消融保真度为 98.2%。报告还比较了 Gated、ProLU 等激活函数，讨论了 Multi-TopK 的渐进恢复性质、k 接近 d_model 时的稠密解问题，并开源代码、GPT-2 small 自编码器套件及特征可视化器。

**阅读价值：**可用于了解训练大规模稀疏自编码器的具体方法（TopK、AuxK、初始化、超参数与并行系统细节），以及在解释性研究中评估自编码器质量的多种指标设计；报告开源了代码和可视化工具，可复现或扩展相关实验。

**证据与限制：**结果基于 GPT-2 small 与 GPT-4 系列模型、64 token 上下文长度和特定网络层设置，外部适用性未验证；probe 指标依赖对'自然特征'的强假设且噪声较大，N2G 解释方法表达力有限；k 接近 d_model 时出现稠密解、多项趋势失效；GPT-4 中大部分特征的随机激活仍未达到充分单义性；报告给出的下游损失对应计算量比例是作者自报的估计，不等于功能等价。

[原文](https://cdn.openai.com/papers/sparse-autoencoders.pdf)
