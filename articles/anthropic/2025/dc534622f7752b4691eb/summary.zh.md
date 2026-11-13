---
article_id: dc534622f7752b4691eb
source_content_hash: 34d507ec582430b25f806b9b2119a9c3d95fb4eadcb02faa154eba046efaace6
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: We measured the impact of data filtering as the performance difference
  between the paired models
validation: schema, Chinese text, exact source anchor, source version
---

# 通过预训练数据过滤提升模型安全性

研究用分类器识别并移除预训练语料中的有害 CBRN 信息，再以等量样本从头训练模型进行配对比较。中等规模模型在指定阈值下的有害能力评测准确率从33.7%降至30.8%，扣除25%的随机基线后，相对下降约33%，所测有益能力未见显著下降。实际过滤中，小型微调分类器优于加入提示式分类器复核的方案，说明合成数据上的分类成绩未必能预测真实语料过滤效果。

**阅读价值：**为训练数据治理提供可参考的实验设计：同时控制训练样本量、评估邻近的良性科学能力，并按随机基线校正有害能力变化。

**证据与限制：**33%不是原始准确率降幅，更不是现实危害下降比例；证据来自模型评测，双用途知识分离仍有难点，恶意微调或上下文提示能恢复多少能力尚待研究。

[原文](https://alignment.anthropic.com/2025/pretraining-data-filtering)
