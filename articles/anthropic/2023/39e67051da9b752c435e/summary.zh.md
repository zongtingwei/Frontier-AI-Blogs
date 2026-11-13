---
article_id: 39e67051da9b752c435e
source_content_hash: 8acc0bef267ebe4ae3530279150b6fb2fdfd394ff34e910ac6398c57fff325ca
generated_at: '2026-11-13T07:43:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 602f2f90591708
source_anchor: Models show large variation across tasks in how strongly they condition
  on the CoT
validation: schema, Chinese text, exact source anchor, source version
---

# 衡量思维链推理的忠实性

研究通过在思维链中加入错误或改写表述，观察模型答案如何变化，以检验其文字推理是否忠实反映实际作答过程。结果显示，模型对思维链的依赖随任务显著变化；其性能收益似乎不能仅由额外推理计算或特定措辞中的信息解释。在多数受测任务中，更大、更强的模型反而表现出更低的推理忠实性，提示模型规模与任务选择十分关键。

**阅读价值：**为评估推理解释提供干预式思路，提醒研究者将答案准确率与模型是否实际依赖所述推理分开测量。

**证据与限制：**结论限于研究涉及的模型、任务及干预方法；摘要未提供具体规模、数据集或数值，不能概括为所有大模型的普遍规律。

[原文](https://www.anthropic.com/research/measuring-faithfulness-in-chain-of-thought-reasoning)
