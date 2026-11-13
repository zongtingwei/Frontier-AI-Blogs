---
article_id: e9dd1299e96b817842af
source_content_hash: 8ae55f74de376c7c8fcac5b9da714dd205b370c22ab3635abab624d1598f4c0d
generated_at: '2026-11-13T07:56:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5099e37d2c1e82
source_anchor: This algorithm elicits a pretrained model’s latent capabilities by
  fine-tuning it on its own labeled data alone,
validation: schema, Chinese text, exact source anchor, source version
---

# 无监督能力引出：通过内部一致性激活预训练模型技能

研究提出内部一致性最大化算法 ICM，通过逻辑一致性与标签间相互可预测性搜索标签，再仅用模型自身生成的标签微调。官方报告，该方法在 Llama 3 的数学验证、常见误解和偏好奖励建模任务上达到数据集标签监督的水平，并超过众包标签监督。研究还训练了 Haiku 奖励模型与助手，分别通过 Rewardbench 和模型偏好评估展示效果。

**阅读价值：**为研究难以获得可靠人工标签时的能力引出提供方法参考，并展示从无监督奖励建模到强化学习训练助手的实验路径。

**证据与限制：**无法引出预训练模型中不显著的技能或任意个人偏好，且依赖大量上下文示例而不适合长输入；助手优势由偏好模型评判，仍需人类任务描述等输入，未证明解决了超人模型对齐。

[原文](https://alignment.anthropic.com/2025/unsupervised-elicitation)
