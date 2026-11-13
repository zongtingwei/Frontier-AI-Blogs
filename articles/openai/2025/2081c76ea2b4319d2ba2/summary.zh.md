---
article_id: 2081c76ea2b4319d2ba2
source_content_hash: ba0ec1a8cfc82d7f92272c5cef13c3c144a427cdf1e7b7d44f65ea55e7641dfb
generated_at: '2026-11-13T07:13:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aace1012931979
source_anchor: The developer always decides what policy to use, so responses are more
  relevant
validation: schema, Chinese text, exact source anchor, source version
---

# 介绍开放权重安全分类模型 gpt-oss-safeguard

文章介绍当时以 Apache 2.0 许可发布研究预览的 gpt-oss-safeguard-120b 和20b，可在推理时读取开发者提供的政策，对消息、回复或完整对话分类并给出理由。官方评测中，两款模型在多政策同时判定任务上优于 gpt-5-thinking，但在 ToxicChat 上略逊于它和内部 Safety Reasoner，体现了灵活调整政策与计算成本之间的权衡。

**阅读价值：**适合参考其“政策与内容共同输入”的分类设计，尤其用于规则频繁变化、标注样本不足或需要解释判定理由的审核流程。

**证据与限制：**当时仍属研究预览；高质量大规模标注训练的专用分类器可能更准确，推理延迟和算力成本也限制全量应用，部分评测差异不具统计显著性。

[原文](https://openai.com/index/introducing-gpt-oss-safeguard)
