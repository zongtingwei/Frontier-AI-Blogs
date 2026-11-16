---
article_id: 7f359411a2732ab3633c
source_content_hash: a3f1ca10cc4eaa95843f5332ecd3affb5225db8fb0665d72c907309e651c1490
generated_at: '2026-11-16T11:21:37+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a3f1ca10cc4eaa95843f
source_anchor: In the decoder, we adopt a merged attention mechanism, combining self-
  and cross-attention
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:37+00:00'
  source_content_hash: a3f1ca10cc4eaa95843f5332ecd3affb5225db8fb0665d72c907309e651c1490
  reading_scope: full_text
---

# T5Gemma 2：支持多模态与长上下文的编码器—解码器模型

博客介绍基于 Gemma 3 的 T5Gemma 2，通过共享编码器与解码器词嵌入、合并解码器自注意力与交叉注意力来减少参数，提供270M-270M、1B-1B和4B-4B三种规格。模型支持图文输入、最高128K token 上下文及140多种语言。官方报告其在若干多模态、长上下文及通用能力评测中优于对应基线，当时发布的是供开发者进一步后训练的预训练检查点。

**阅读价值：**可作为研究编码器—解码器架构、图文任务与长文档处理的模型基础，并参考其参数压缩设计开展小模型实验。

**证据与限制：**官方未发布后训练或指令微调检查点；展示的后训练结果仅采用少量监督微调，未使用强化学习。预训练与后训练使用不同评测，图间分数不可直接比较；能力优势不表示所有任务均胜出，部署前仍需针对任务后训练。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2)
