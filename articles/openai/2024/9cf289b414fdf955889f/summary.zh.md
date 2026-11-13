---
article_id: 9cf289b414fdf955889f
source_content_hash: 57a5490a32832f8e1dead65dfb672270c9d97e17eed4b758cb09200aa8a69af9
generated_at: '2026-11-13T07:32:50+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 629771e6711d5d
source_anchor: Deliberative alignment training uses a combination of process- and
  outcome-based supervision
validation: schema, Chinese text, exact source anchor, source version
---

# 审慎对齐：通过推理提升语言模型安全性

文章提出 deliberative alignment，直接让推理模型学习人类编写的安全规范，并在回答前推理其适用方式。方法先生成引用规范的思维链数据进行监督微调，再以可访问规范的奖励模型开展强化学习，无需人工标注完成答案；官方报告 o1 在多项安全基准中同时减少有害回答与良性请求的误拒绝，并显示分布外泛化能力。

**阅读价值：**为研究规范驱动的对齐训练提供方法参考，尤其适合分析合成数据、过程监督与结果奖励如何共同塑造安全边界。

**证据与限制：**结果主要衡量所选基准上的规范遵循与越狱鲁棒性，不能证明全面安全；无需人工标注答案不意味着无需人类制定规范，能力增强仍可能扩大潜在风险。

[原文](https://openai.com/index/deliberative-alignment)
