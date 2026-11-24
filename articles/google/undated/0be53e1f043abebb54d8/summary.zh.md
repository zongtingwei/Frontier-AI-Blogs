---
article_id: 0be53e1f043abebb54d8
source_content_hash: 68c04a869ce5769e6b098fc05645e5fabfb63bceea1ec4a8f408b6b0adae163e
generated_at: '2026-11-24T06:26:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 68c04a869ce5769e6b09
source_anchor: maps text (incl. code), images, video, and audio inputs---and combinations
  thereof---into a single, unified 768-dimensional vector space
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:20+00:00'
  source_content_hash: 68c04a869ce5769e6b098fc05645e5fabfb63bceea1ec4a8f408b6b0adae163e
  reading_scope: full_text
---

# EmbeddingGemma 2 模型卡：740M 参数多模态嵌入模型

报告介绍 EmbeddingGemma 2，一个由 Google DeepMind 开发的开源多模态嵌入模型，将文本（含代码）、图像、视频和音频映射到统一的 768 维向量空间。模型总参数 740M，由 130M transformer 骨干、140M embedder 及可选择性加载的视觉（170M）和音频（300M）编码器组成，基于 Gemma 4 架构，支持 100+ 语言、8192 token 上下文窗口。模型采用 Matryoshka Representation Learning，输出可截断至 512/256/128 维；截断至 256d 质量接近无损（MTEB 多语言从 61.36 降至 60.41），128d 则多模态质量明显下降（MMEB v2 从 59.01 降至 45.65），向量存储最多可减少 6 倍。评测显示代码任务 NDCG@10 为 78.68，较前代提升约 14%；MIEB lite 65.67、MMEB v2 视频检索 Hit@1 50.67、MSEB 检索 MRR@10 69.54。报告还给出使用最佳实践：文本任务需加任务指令前缀（检索等非对称任务与分类等对称任务前缀不同），多模态输入通过 `<|image|>` 等占位符混入共享上下文（图像 280 token/张、视频 140 token/帧、音频 25 token/秒），推理须用 bfloat16 或 float32（float16 会产生 NaN 或静默劣化）。预训练数据截止 2025 年 1 月，覆盖 140+ 语言，经 CSAM 和敏感数据过滤；模型为预训练嵌入模型，无后训练安全对齐，应用层安全由部署者负责。

**阅读价值：**可用于了解如何在消费级设备上部署小型多模态嵌入模型：按模态选择性加载编码器（纯文本仅 270M）、用 MRL 截断降存储成本、按任务选择指令前缀，以及避免 float16 精度陷阱；截断维度对照表可直接指导向量库的存储-质量权衡决策。

**证据与限制：**基准结果均为 Google 自报的全精度检查点分数，未含第三方复现；各模态基准（MIEB、MMEB v2、MSEB、MAEB）与前代无可比基线。128d 截断多模态质量显著下降，官方建议先在自有工作负载上验证。模型性能因语言、数据偏差和任务复杂度而异；安全过滤仅作用于预训练数据，嵌入表示的下游风险由开发者评估。

[原文](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2)
