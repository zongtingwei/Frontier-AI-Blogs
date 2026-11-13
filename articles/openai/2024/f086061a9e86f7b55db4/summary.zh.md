---
article_id: f086061a9e86f7b55db4
source_content_hash: 9e60dd397498329872c48ec9dbd3a8973c15957e08c8c009c13c4c721f4869d6
generated_at: '2026-11-13T06:46:27+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4b21b1cac7ef0c
source_anchor: Stored Completions can be used as a training file when creating a fine-tuned
  model.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI API 模型蒸馏：整合数据存储、评测与微调

文章介绍当时推出的模型蒸馏工作流，将 Stored Completions、测试版 Evals 与微调整合，让开发者用 GPT‑4o、o1‑preview 等模型的输出训练成本较低的模型。示例先建立 GPT‑4o mini 的任务评测，再收集和筛选 GPT‑4o 输入输出对，完成微调后重新评测。若性能未达要求，则继续改进数据、训练参数或补充薄弱场景样本，以判断是否适合生产部署。

**阅读价值：**提供从基线评测、生产样本整理到迭代微调的完整流程，便于设计针对特定任务的成本与性能优化实验。

**证据与限制：**文中未给出具体任务的性能或成本实测，蒸馏不保证小模型全面达到大模型水平；产品开放范围、测试状态及免费额度均为当时安排。

[原文](https://openai.com/index/api-model-distillation)
