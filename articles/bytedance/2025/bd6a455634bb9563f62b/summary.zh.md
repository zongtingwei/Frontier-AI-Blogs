---
article_id: bd6a455634bb9563f62b
source_content_hash: aac12ce29857c3dcb5232caec80079d0126c8eade04d96d3c3754873bc91f9ee
generated_at: '2026-12-16T12:54:04+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: aac12ce29857c3dcb523
source_anchor: By employing model-centric data and training parameter configurations,
  the open-source 4B-parameter model Qwen3-4B achieved accuracies
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:03+00:00'
  source_content_hash: aac12ce29857c3dcb5232caec80079d0126c8eade04d96d3c3754873bc91f9ee
  reading_scope: full_text
---

# POLARIS：面向小模型的模型自适应强化学习方案

POLARIS由字节跳动Seed与港大、复旦提出，按目标模型动态筛难题、调节采样温度，并用YaRN长度外推和多阶段长上下文RL训练。Qwen3-4B经700步RL后，AIME25/24准确率达79.4%/81.2%，官方称接近Qwen3-235B；超过32K token的回答经YaRN后准确率由26%升至50%以上，方法、数据、代码和模型已开源。

**阅读价值：**提供可复现的数据难度更新、温度分区与动态调整、RoPE外推及训练长度选择方法，适合小模型数学推理RL实验。

**证据与限制：**结论主要基于三个模型、五项推理基准及特定长文本样本，AIME接近大模型不代表通用能力相当。最佳温度、首阶段长度和数据分布依模型而异，官方明确不存在通用超参数。

[原文](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
