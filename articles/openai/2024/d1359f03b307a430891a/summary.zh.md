---
article_id: d1359f03b307a430891a
source_content_hash: 185e7f661a8544da9b41ab90685a0b2bc10b133d9c984933ed38b8475b5f1f05
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: Unless otherwise specified, we evaluated o1 on the maximal test-time
  compute setting.
validation: schema, Chinese text, exact source anchor, source version
---

# 让大语言模型学会推理：OpenAI o1 的训练与评测

文章介绍通过大规模强化学习训练的 OpenAI o1，强调模型可在回答前进行内部推理，其表现随训练计算量和推理时计算量增加而改善。官方评测显示，o1 在数学、编程和科学问答等推理任务上优于 GPT‑4o，AIME 单次采样得分约74%，多样本共识与重排可进一步提高；文章还讨论推理对安全行为的作用，以及只向用户展示推理摘要的决定。

**阅读价值：**有助于理解推理时计算扩展，并在比较模型时区分单次采样、多次采样筛选及专项编程训练的效果。

**证据与限制：**多数 o1 结果采用最大推理计算设置，不能与任意成本条件直接比较；GPQA 表现不代表全面超越博士，专项 IOI 模型也不等同于普通 o1。原文另注明相关型号已退役或弃用。

[原文](https://openai.com/index/learning-to-reason-with-llms)
