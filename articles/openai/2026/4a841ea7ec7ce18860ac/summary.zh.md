---
article_id: 4a841ea7ec7ce18860ac
source_content_hash: 3950b810811d0970ea90e5584363cf27801786300a60303b4a5b768ebdbeabcd
generated_at: '2026-11-13T07:05:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 24fb6b8e276cde
source_anchor: At launch, Codex-Spark has a 128k context window and is text-only.
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑5.3‑Codex‑Spark：面向实时编程的低延迟模型

文章介绍面向实时编程的较小模型 GPT‑5.3‑Codex‑Spark，当时以研究预览形式向 ChatGPT Pro 用户推出，并由 Cerebras 硬件提供低延迟推理。官方报告其生成速度超过每秒 1,000 tokens，发布时支持 128k 上下文且仅接收文本，默认侧重小范围修改，不主动运行测试。文章同时介绍连接和推理链路优化，并称其在软件工程基准中以较短时间完成任务，定位于快速交互迭代。

**阅读价值：**可用于理解实时编程助手在模型规模、推理硬件和端到端延迟之间的取舍，并据此规划需要快速反馈的编辑流程。

**证据与限制：**速度与基准表现为官方报告，任务耗时采用分项估算；正文未提供具体基准得分，研究预览还受独立限额、容量和文本输入范围限制。

[原文](https://openai.com/index/introducing-gpt-5-3-codex-spark)
