---
article_id: aec54e92a7f337565410
source_content_hash: e49ba862399908dbe73fd4e2ffaf527ee163aa6fe36dd51bc79c43a674817532
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: safe-completion is a new safety-training approach to maximize model
  helpfulness within safety constraints.
validation: schema, Chinese text, exact source anchor, source version
---

# 从直接拒绝到安全作答：以输出为中心的安全训练

文章介绍 GPT‑5 的 safe-completions 方法，将安全训练重点从判断用户输入后选择服从或拒绝，转向约束输出本身：对违规回答按严重程度惩罚，并在安全回答中奖励有用性。面对意图不明的双用途问题，模型可提供高层次说明、部分回答或安全替代方案。官方报告生产模型比较和受控实验中安全性与有用性均有改善，且错误输出的危害严重程度更低。

**阅读价值：**为双用途任务的训练目标和评估设计提供参考，可同时考察输出是否安全、安全回答是否有帮助，以及失误的严重程度。

**证据与限制：**输入未呈现图表具体数值或完整实验方法；生产模型间差异不能单独归因于该训练方法，有用性指标也限定于安全回答，结果不意味着所有危险输出均被消除。

[原文](https://openai.com/index/gpt-5-safe-completions)
