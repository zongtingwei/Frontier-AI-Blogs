---
article_id: cf1fc29358d7d00546ee
source_content_hash: 5d54c327446cf929c1f38fa5a71ea1cb091eeac40796ba67410d127163d8a81e
generated_at: '2026-11-16T11:05:47+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5d54c327446cf929c1f3
source_anchor: more than 400 sparse autoencoders with more than 30 million learned
  features in total
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:47+00:00'
  source_content_hash: 5d54c327446cf929c1f38fa5a71ea1cb091eeac40796ba67410d127163d8a81e
  reading_scope: full_text
---

# Gemma Scope：面向 Gemma 2 的开源稀疏自编码器套件

博客介绍 Gemma Scope，一套针对 Gemma 2 2B 和 9B 模型每层及子层输出训练的稀疏自编码器（SAE）开源套件，共超过400个 SAE、超过3000万个学习到的特征，用于机制可解释性研究。该套件采用新的 JumpReLU SAE 架构以降低重构误差，训练使用了约相当于 Gemma 2 9B 训练计算量15%的算力，并保存约20 PiB 激活值。博客同时开源了支撑可解释性工作的 Mishax 工具。

**阅读价值：**可解释性研究者可直接使用这些免费开放的 SAE 权重和 Neuronpedia 交互演示，分析 Gemma 2 内部特征的层级演化与组合，或扩展电路分析、幻觉与越狱等研究。

**证据与限制：**特征由模型自动发现，其含义需研究者通过激活样例人工解读，且很多特征可能重叠；博客未提供下游应用效果的验证结果。

[原文](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models)
