---
article_id: 3dc638892aef87dea3f3
source_content_hash: dee5cf0923edbecd055921ee09747525640e526c8d917e90dd5a48aff9259528
generated_at: '2026-11-16T11:06:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: dee5cf0923edbecd0559
source_anchor: a 4x smaller model trained on 4x more data would have been preferable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  source_content_hash: dee5cf0923edbecd055921ee09747525640e526c8d917e90dd5a48aff9259528
  reading_scope: full_text
---

# 计算最优的大语言模型训练分析：Chinchilla 表明当时大模型过大而数据不足

DeepMind 博客介绍一项实证研究：通过训练不同规模和不同 token 数的模型，估计给定算力预算下模型参数量与训练数据量的最优权衡。主要发现是当时的大语言模型相对其算力预算过大、训练数据不足——用训练 Gopher 的 FLOPs，训练一个小 4 倍、数据多 4 倍的模型更优。据此训练的 Chinchilla（700 亿参数、1.3 万亿 token）在与 Gopher 相同算力下在几乎所有评测任务上超过 Gopher 及其他更大模型；博客还预测在 PaLM 的算力预算下，1400 亿参数、3 万亿 token 是最优配置。

**阅读价值：**提供了在固定算力预算下选择模型规模与训练数据量的实证方法与结论，可用于规划大规模训练的资源分配；小模型推理成本更低这一分析对部署决策有直接参考意义。

**证据与限制：**结论基于当时实验的算力范围与训练数据（与 PaLM 语料不同，博客承认预测有此差异）；具体数值预测（如 1400 亿参数/3 万亿 token）为方法外推，属计算预测而非实测结果。

[原文](https://deepmind.google/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training)
