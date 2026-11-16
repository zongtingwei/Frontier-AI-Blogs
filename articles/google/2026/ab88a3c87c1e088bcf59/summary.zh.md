---
article_id: ab88a3c87c1e088bcf59
source_content_hash: 73fea0c7c2c159476138cdea8dbc7898b04c6381bfef79236640be2589f0f4a8
generated_at: '2026-11-16T11:20:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 73fea0c7c2c159476138
source_anchor: Instead, it generates entire blocks of text simultaneously, delivering
  up to 4x faster text generation on GPUs.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:27+00:00'
  source_content_hash: 73fea0c7c2c159476138cdea8dbc7898b04c6381bfef79236640be2589f0f4a8
  reading_scope: full_text
---

# DiffusionGemma：以文本扩散提升本地生成速度

博客介绍实验性开放模型 DiffusionGemma：26B MoE 总参数、推理激活 3.8B，采用 Apache 2.0 许可，每次并行生成 256 个 token，并通过迭代修正文本。官方报告其在专用 GPU 上最高提速 4 倍，单张 H100 超过 1000 token/s、RTX 5090 超过 700 token/s；量化后可纳入 18GB 显存。双向注意力适合行内编辑、代码填充等非线性任务，Unsloth 还展示了数独微调示例。

**阅读价值：**可用于评估本地低并发交互、快速迭代和非线性文本生成方案，并参考 MLX、vLLM、Transformers 等部署及微调路径。

**证据与限制：**速度为官方在指定硬件上的报告，整体输出质量低于标准 Gemma 4；高 QPS 云服务中收益递减且成本可能更高，追求最高质量时官方建议采用标准 Gemma 4。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation)
