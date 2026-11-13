---
article_id: a58fadf0d59c29b53b33
source_content_hash: 00007e55840db276666fbbc65d97930dcffbca413b5d731480aa093ecc3a44bb
generated_at: '2026-11-13T07:30:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ffffc6a8186d
source_anchor: a benchmark evaluating the ability of AI agents to replicate state-of-the-art
  AI research.
validation: schema, Chinese text, exact source anchor, source version
---

# PaperBench：评测AI智能体复现AI研究的能力

PaperBench要求智能体从零复现20篇ICML 2024 Spotlight和Oral论文，包括理解贡献、开发代码和执行实验。研究与论文作者共同制定分层评分标准，形成8,316个可独立评分的子任务，并开发自动评分模型及其评测基准。官方测试中，搭配开源运行框架的Claude 3.5 Sonnet（New）平均复现得分为21.0%，模型尚未超过在部分任务上参与测试的人类基线。

**阅读价值：**为研究型智能体评估提供从论文理解到实验执行的任务框架，分层评分方式有助于定位复现流程中的具体能力缺口。

**证据与限制：**21.0%是平均复现评分，不是完整复现论文的比例；人类比较只覆盖部分任务，短文未给出评分模型误差、资源预算或详细实验设置。

[原文](https://openai.com/index/paperbench)
