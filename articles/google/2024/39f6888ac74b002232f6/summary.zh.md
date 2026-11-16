---
article_id: 39f6888ac74b002232f6
source_content_hash: 73dc5c005bd7f97a46794160637dca2c26527341c15d9cab687b86b2edc32a20
generated_at: '2026-11-16T11:21:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 73dc5c005bd7f97a4679
source_anchor: AlphaFold 3 uses a generative model that’s based on diffusion
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:22+00:00'
  source_content_hash: 73dc5c005bd7f97a46794160637dca2c26527341c15d9cab687b86b2edc32a20
  reading_scope: full_text
---

# AlphaFold 3的构建：扩展分子类型、引入扩散生成与无序区蒸馏

博客解释AlphaFold 3如何从蛋白质结构预测扩展到包含DNA、RNA和配体的分子复合物预测：扩大训练数据中的分子类型，并用扩散生成模型替代最终结构生成阶段的定制几何模块。由于训练数据未包含蛋白质无序区，扩散模型会错误生成有序结构，团队因此使用AlphaFold 2预测结构进行蒸馏训练。官方还介绍免编程的AlphaFold Server，可输出结构及置信度指标，并报告推出后已生成超过100万个结构。

**阅读价值：**可帮助理解多类生物分子联合建模的架构变化，以及用已有模型预测补充训练信号的思路；对分子结合、化学修饰和药物设计研究具有方法参考价值。

**证据与限制：**本文是团队访谈式技术概述，未提供详细基准、误差分布或实验验证方案。结构及相互作用预测属于计算结果，使用量不代表准确性，也不能直接证明结合亲和力、药物疗效或临床获益；需结合置信度与独立实验评估。

[原文](https://blog.google/innovation-and-ai/products/how-we-built-alphafold-3)
