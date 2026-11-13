---
article_id: 4333d4aec146e3ead1e5
source_content_hash: c7ff1c2a5b76b2352e800b1e2c598c73d4518d1e3547f9445e7c2fa574cee63a
generated_at: '2026-11-13T06:29:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 349bd5989c11a9
source_anchor: We tested the models using 1,350 pairs of prompts across 9 task types
  and 150 topics.
validation: schema, Chinese text, exact source anchor, source version
---

# 衡量 Claude 的政治偏见

Anthropic 介绍通过系统提示和角色特质训练促进政治观点的公平对待，并公开自动化配对提示评测，以同一议题的相反立场比较回答深度、反方观点与拒答情况。评测覆盖六款模型、150 个议题和 1,350 对提示，官方报告 Opus 4.1 与 Sonnet 4.5 的公平对待得分分别为 95% 和 94%。主要评分由 Sonnet 4.5 完成，其他模型评分的抽样检查得到大体一致的结果。

**阅读价值：**公开的数据集与评分提示可供研究者复现，帮助把政治偏见拆成可检查的回答不对称、反方观点呈现和拒答等维度。

**证据与限制：**结果主要适用于美国政治议题的单轮交互；模型配置和系统提示并不完全一致，自动评分及指标选择也可能影响排名，不能据此认定模型在所有政治语境中无偏见。

[原文](https://www.anthropic.com/research/political-even-handedness)
