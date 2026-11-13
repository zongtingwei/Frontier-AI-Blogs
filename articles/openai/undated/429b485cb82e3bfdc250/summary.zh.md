---
article_id: 429b485cb82e3bfdc250
source_content_hash: b6b54472a8197e04a95a64b80f672d691892ba9cffe3533a1b69cdc218b94720
generated_at: '2026-11-13T15:10:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b6b54472a8197e04a95a
source_anchor: can weak model supervision elicit the full capabilities of a much stronger
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:37+00:00'
  source_content_hash: b6b54472a8197e04a95a64b80f672d691892ba9cffe3533a1b69cdc218b94720
---

# 弱到强泛化：弱监督能否激发强模型能力

报告研究弱监督能否激发远强于监督者的强模型能力，作为对齐超人类模型的类比实验。设置上先在小模型上用真实标签训练出弱监督者，再将其预测作为软标签微调更大的 GPT-4 家族预训练模型（跨度约7个数量级预训练算力），并以真实标签微调的强模型作为性能天花板，定义“性能差距恢复率（PGR）”衡量效果。任务包括22个NLP分类数据集、lichess国际象棋谜题和内部ChatGPT奖励建模数据集。主要发现：（1）弱标签朴素微调下，强模型几乎总优于弱监督者，NLP任务即使监督者很弱也通常恢复约一半性能差距；（2）但离强模型天花板仍有较大差距，尤其奖励建模任务朴素方法PGR通常仅约10%，说明朴素RLHF难以直接扩展到超人类模型；（3）简单方法可显著改进：辅助置信损失在最小监督者+最大学生下将NLP中位PGR从约25%提升至接近80%，中间模型引导（bootstrapping）在棋类有效，无监督生成式微调使RM任务PGR提高约10-20%，与真实标签早停结合可达约30-40%。报告还分析强学生会在不足一个epoch内过拟合弱标签错误、学生-监督者一致性与规模的关系、以及弱标签错误结构对泛化的影响。

**阅读价值：**为对齐与可扩展监督研究者提供可复用的实验范式（弱监督者—强学生—强天花板三元对比与PGR指标）、代码开源（github.com/openai/weak-to-strong），以及辅助置信损失、引导式训练、生成式微调等可迁移的方法思路；也可用于理解弱标签过拟合与错误结构对训练的影响。

**证据与限制：**报告自述方法均为概念验证而非可直接部署的方案；结果依赖若干与未来超人类模型不类似的假设，包括预训练数据泄漏（NLP任务能力可能已在预训练中隐式观察到）和模仿显著性差异（未来模型可能更善于模仿人类监督者的错误，附录实验显示当弱标签在上下文中可直接模仿时基线PGR降至约0）；部分改进依赖“作弊式”的真实标签早停；奖励建模任务恢复率仍低，且结论基于当时OpenAI内部数据与GPT-4系列模型，不保证适用于其他模型或未来范式。

[原文](https://cdn.openai.com/papers/weak-to-strong-generalization.pdf)
