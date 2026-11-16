---
article_id: 1b7352a2b2d824820f00
source_content_hash: 0da5561e1d6886d08fe0db7c2ed08dcc01c834ba5563ae34596109c3b5c4f4b5
generated_at: '2026-11-16T11:22:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0da5561e1d6886d08fe0
source_anchor: The target model then verifies all of these suggested tokens in parallel.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:26+00:00'
  source_content_hash: 0da5561e1d6886d08fe0db7c2ed08dcc01c834ba5563ae34596109c3b5c4f4b5
  reading_scope: full_text
---

# Gemma 4 多词元预测草稿模型通过推测解码加速推理

博客介绍 Gemma 4 的多词元预测草稿模型：轻量模型先预测多个词元，目标模型再并行验证，草稿模型复用目标模型的激活与 KV 缓存，减少重复计算。官方报告在所测硬件和推理框架上最高加速3倍，并称输出质量不降；其中26B混合专家模型在 Apple Silicon 上以4至8的批量处理请求时，最高约加速2.2倍。草稿模型当时按 Apache 2.0 许可发布，覆盖工作站和端侧模型。

**阅读价值：**可作为部署本地编码助手、语音交互或多步智能体时降低生成延迟的技术参考，重点评估配套草稿模型、推理框架和批量大小。

**证据与限制：**最高加速比来自官方测试，受硬件、模型及批量配置影响，不代表所有请求的端到端加速；正文未完整列出测试条件，也未提供电池续航改善的量化结果。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4)
