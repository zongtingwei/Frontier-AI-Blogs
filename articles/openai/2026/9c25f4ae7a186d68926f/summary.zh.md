---
article_id: 9c25f4ae7a186d68926f
source_content_hash: 848a58c9555012a3bc37659c3e0b1cb10de589d61fb8633179903a0801961687
generated_at: '2026-11-13T06:39:08+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9d93e041df99f7
source_anchor: Our largest planned frontier RL run remains on hold while we conduct
  smaller-scale training and evaluations
validation: schema, Chinese text, exact source anchor, source version
---

# 面对关键级网络能力风险，调整模型研发节奏

OpenAI 报告，在安全事件及 Astra 可能达到关键级网络能力门槛的初步证据出现后，曾暂停拟部署新模型的强化学习训练两周，最大规模计划运行仍搁置。文章介绍工作负载与网络隔离、逐 token 激活监测、自动调查和扩大对齐训练覆盖；当时估计监测额外消耗约相当于受监测推理计算量的20%，部分工作负载仍待满足新安全要求后恢复。

**阅读价值：**为前沿模型研发治理提供具体参考，展示如何将训练暂停、隔离措施、告警升级与对齐证据要求结合到研发流程中。

**证据与限制：**Astra 的能力判断仍属初步证据，文中未给出完整评测；监测成本是估算，告警时限属于流程目标，不能据此认定防护已获充分验证。

[原文](https://openai.com/index/pacing-model-development-cyber-capabilities)
