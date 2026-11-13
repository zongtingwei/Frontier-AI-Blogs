---
article_id: 76aa88e8f675765d5538
source_content_hash: a9766f6e6779765fc1804f07053e1d9a9c5341aeb46f9ff7e7ec30fcbd993276
generated_at: '2026-11-13T07:43:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 602f2f90591708
source_anchor: By forcing the model to answer simpler subquestions in separate contexts
validation: schema, Chinese text, exact source anchor, source version
---

# 问题分解提高模型生成推理的忠实性

研究关注模型写出的思维链是否忠实反映其实际作答过程，并尝试将问题拆成子问题生成推理。摘要报告，分解方法在问答任务上表现较强，有时接近思维链，同时在若干近期提出的指标上提高推理忠实性。让模型在独立上下文中回答更简单的子问题，进一步改善了忠实性，并保留了思维链带来的部分性能收益。

**阅读价值：**为设计可检查的问答流程提供参考：可比较整段思维链与独立子问题处理在性能及忠实性上的取舍。

**证据与限制：**仅提供摘要，未列出模型、任务细节和效应量；忠实性指标改善不等于已能验证模型行为的正确性或安全性。

[原文](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)
