---
article_id: 1b3ed2fcc6056af210af
source_content_hash: bd50a5d2f94ca4db6d01eec5ba381e824b78e87cb8c290e1bdb5a598e544ed70
generated_at: '2026-11-16T11:21:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bd50a5d2f94ca4db6d01
source_anchor: Today, we are releasing new checkpoints optimized with Quantization-Aware
  Training
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:08+00:00'
  source_content_hash: bd50a5d2f94ca4db6d01eec5ba381e824b78e87cb8c290e1bdb5a598e544ed70
  reading_scope: full_text
---

# Gemma 4 QAT 模型降低移动端与笔记本内存需求

博客发布 Gemma 4 的 QAT 检查点，在训练中模拟量化，以减轻压缩后的质量损失，覆盖 Q4_0 和移动专用格式。移动格式采用静态激活、逐通道量化、对 token 生成部分进行定向 2-bit 压缩，并优化嵌入与 KV cache；官方称 E2B 内存降至 1GB，不含 Per-Layer Embeddings 的纯文本版本低于 1GB。其整体质量据官方结果高于标准 PTQ 基线。

**阅读价值：**可按硬件选择 GGUF/llama.cpp、vLLM、Ollama、LM Studio、LiteRT-LM、Transformers.js、MLX 等路径，在桌面、手机、网页或服务器部署，并结合 MTP QAT 保留加速。

**证据与限制：**质量比较和内存数字均为官方报告，正文未给具体基准分数；显存表仅为加载模型的近似需求，实际速度、续航和质量仍取决于设备与配置。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4)
