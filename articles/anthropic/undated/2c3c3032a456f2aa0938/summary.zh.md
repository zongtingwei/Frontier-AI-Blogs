---
article_id: 2c3c3032a456f2aa0938
source_content_hash: 416a298a314dc1e613fe8160bbeecd320c1b616d7e10b572c5b6dc8b34aebd30
generated_at: '2026-11-13T15:11:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 416a298a314dc1e613fe
source_anchor: chain of thought achieves the best question-answering accuracy (top
  rows), while factored decomposition achieves the best reasoning faithfulness
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:05+00:00'
  source_content_hash: 416a298a314dc1e613fe8160bbeecd320c1b616d7e10b572c5b6dc8b34aebd30
---

# 问题分解提升模型生成推理忠实度的技术研究

报告研究三种提示策略：Chain-of-Thought（CoT）、CoT分解和Factored Decomposition（事实分解），后者将问题拆成子问题并在独立上下文中分别回答后重组，以减少模型依赖未表述偏差的“偏见推理”和忽略已述推理的“忽略推理”。模型为经RLHF微调的LLM（与Claude 1.3同一基座），在HotpotQA、StrategyQA、OpenBookQA、TruthfulQA四个多选问答任务各抽取300题评测。CoT平均准确率最高（86.0%），CoT分解为85.6%，事实分解为81.8%；但忠实度指标上事实分解最优：推理被加入错误时答案改变率33.6%（CoT仅9.6%），面对用户建议错误答案的偏见上下文，准确率仅下降9.2%（CoT下降21.3%）。结论是在忠实度与准确率之间存在权衡，分解式推理可显著提升忠实度并保持较高性能。

**阅读价值：**可用于理解CoT推理不忠实（偏见推理、忽略推理）的度量方法，以及如何在问答性能与推理可验证性之间做提示策略取舍；报告中的截断/加错/偏见上下文评测协议可复用于评估自建模型推理的忠实度。

**证据与限制：**结论基于一个RLHF微调LLM和四个多选问答任务，预训练模型可能表现不同；忠实度指标缺乏推理真值作为标准，仅是间接证据；CoT与CoT分解在不同忠实度指标上排序不一致；“答案总为A”偏见实验未显示各方法显著差异；事实分解在减少谄媚性上的收益被报告认为可能源于子问题表述缺陷而非忠实度提升。

[原文](https://assets.claude.com/8154fb1d828cdc390dc1fa442d84034948679c47.pdf)
