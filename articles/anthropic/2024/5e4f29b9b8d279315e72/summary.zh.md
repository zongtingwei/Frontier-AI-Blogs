---
article_id: 5e4f29b9b8d279315e72
source_content_hash: 0cbdb6b491cc54b1930166e5aaeb7295f8cce1e0327be93c504e41cc10471d12
generated_at: '2026-11-13T07:34:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ddbfdad3331ee0
source_anchor: Ignoring question clustering may lead researchers to inadvertently
  detect a difference in model capabilities
validation: schema, Chinese text, exact source anchor, source version
---

# 用统计方法改进模型评测

文章讨论模型分数差异究竟来自真实能力还是题目抽样与回答随机性，并提出五项统计建议：报告标准误、对相关题目聚类、降低题内方差、分析配对差异及开展功效分析。对于思维链评测，建议重复采样后先计算每题均分；模型比较则利用共同题目进行配对分析。作者指出，忽略题目聚类可能明显低估不确定性，从而误判模型之间的差异。

**阅读价值：**可指导评测报告添加置信区间、采用题目级配对比较，并依据目标效应大小规划题量和重复采样预算。

**证据与限制：**统计推断依赖抽样分布、相关结构及相应假设；同分布题目上的精确估计不代表现实任务的全面能力，统计方法也不能解决所有评测有效性问题。

[原文](https://www.anthropic.com/research/statistical-approach-to-model-evals)
