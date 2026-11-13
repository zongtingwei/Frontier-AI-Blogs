---
article_id: 34508b0b103bf74b414e
source_content_hash: 9cb3d21bb4de830921297bf5dbeb413f1e1e4392033fe298898314f43a94fcb4
generated_at: '2026-11-13T07:43:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d545084ce42c7a
source_anchor: Extracting reference quotes relevant to the question before answering
validation: schema, Chinese text, exact source anchor, source version
---

# 面向 Claude 长上下文窗口的提示工程

文章以政府文档随机拼接形成的长上下文选择题，测试先提取相关引文、再回答，以及提供文档内其他段落问答示例的效果，主要评估 Claude Instant 1.2，并对照 Claude 2。官方报告，引文提取和上下文相关示例通常有助于召回，通用知识示例帮助不明显，但文末答案的表现可能下降。Claude 2 在所比较策略下的准确率由 0.939 升至 0.961，相当于错误减少约 36%。

**阅读价值：**为长文档问答提供可复现的提示设计参考：先定位证据，使用同一上下文的示例，并检查答案位置与提示布局对表现的影响。

**证据与限制：**问题由模型生成，并剔除了短上下文中答错的题目；无相关材料时仍有 34% 答对率，说明存在猜测线索。实验是合成选择题，且正文对上下文长度有不同表述，不能直接推广到所有长文任务。

[原文](https://www.anthropic.com/news/prompting-long-context)
