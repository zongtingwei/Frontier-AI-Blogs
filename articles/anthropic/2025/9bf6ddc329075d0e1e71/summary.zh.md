---
article_id: 9bf6ddc329075d0e1e71
source_content_hash: befe1dc14596d58098c23de78b91c2eab4388105d9a08adda3c5a6315e0e9838
generated_at: '2026-11-13T07:13:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aace1012931979
source_anchor: our experiments suggest that models possess some genuine capacity to
  monitor and control
validation: schema, Chinese text, exact source anchor, source version
---

# 大语言模型表现出内省迹象

研究通过向模型内部激活注入已知概念，将自我报告与内部状态对照，发现部分 Claude 模型能在提及概念前察觉异常，也会依据先前激活判断输出是否符合自身意图。实验还显示，指令和激励可以调节相关概念的内部表征；但最佳注入方案下，Opus 4.1 仅约20%的试验表现出这种觉察，结果支持有限、依赖条件的内省能力。

**阅读价值：**为检验模型自我解释提供了可干预的实验方法，可作为研究透明度、行为调试及自我报告可信度的参考。

**证据与限制：**实验主要依赖人工注入和特定提示，不能证明自然场景中的可靠内省，更不能证明意识；概念向量的含义和底层机制仍不确定。

[原文](https://www.anthropic.com/research/introspection)
