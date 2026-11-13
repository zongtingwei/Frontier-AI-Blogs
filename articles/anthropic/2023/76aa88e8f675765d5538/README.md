# 问题分解提高模型生成推理的忠实性

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-07-18

研究关注模型写出的思维链是否忠实反映其实际作答过程，并尝试将问题拆成子问题生成推理。摘要报告，分解方法在问答任务上表现较强，有时接近思维链，同时在若干近期提出的指标上提高推理忠实性。让模型在独立上下文中回答更简单的子问题，进一步改善了忠实性，并保留了思维链带来的部分性能收益。

### 用途

为设计可检查的问答流程提供参考：可比较整段思维链与独立子问题处理在性能及忠实性上的取舍。

### 证据与限制

仅提供摘要，未列出模型、任务细节和效应量；忠实性指标改善不等于已能验证模型行为的正确性或安全性。

[原文](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)
