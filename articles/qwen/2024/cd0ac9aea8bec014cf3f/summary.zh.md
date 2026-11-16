---
article_id: cd0ac9aea8bec014cf3f
source_content_hash: 1bb7584a57b71d099ac9df0d959b6d176a444613f758642b6fcad7e5660b3392
generated_at: '2026-11-16T12:47:16+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1bb7584a57b71d099ac9
source_anchor: We have extended the model's context length from 128k to **1M**
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:15+00:00'
  source_content_hash: 1bb7584a57b71d099ac9df0d959b6d176a444613f758642b6fcad7e5660b3392
  reading_scope: full_text
---

# Qwen2.5-Turbo：上下文扩展至 1M token

博客介绍 Qwen2.5-Turbo，将上下文长度从 128K 扩展到 1M token（约百万英文词或 150 万汉字），在 1M 长度 Passkey Retrieval 任务达到 100% 准确率，RULER 得分 93.1，超过 GPT-4 的 91.6。通过稀疏注意力机制，1M token 输入的首 token 时间从 4.9 分钟降至 68 秒，加速 4.3 倍；价格维持每百万 token 0.3 元。当时经阿里云 API 和 HuggingFace/ModelScope Demo 提供。

**阅读价值：**可了解该版本的长上下文性能指标与推理优化数据，及 OpenAI 兼容 API 的调用方式；Demo 示例展示长小说摘要、仓库级代码助手等长文本应用场景。

**证据与限制：**性能数据为官方自报；官方承认模型在实际长序列任务中表现仍不稳定，推理成本限制了大模型的使用；价格与可用性为发布时信息，不代表当前状态。

[原文](https://qwenlm.github.io/blog/qwen2.5-turbo)
