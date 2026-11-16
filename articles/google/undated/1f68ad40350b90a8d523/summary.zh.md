---
article_id: 1f68ad40350b90a8d523
source_content_hash: 0518f5bbd4e5a331baa0a61514453d9413114646fce1011cb14a3712d32eb0ea
generated_at: '2026-11-16T15:49:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0518f5bbd4e5a331baa0
source_anchor: EmbeddingGemma is a 300M parameter, state-of-the-art for its size,
  open embedding model from Google
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:37+00:00'
  source_content_hash: 0518f5bbd4e5a331baa0a61514453d9413114646fce1011cb14a3712d32eb0ea
  reading_scope: full_text
---

# EmbeddingGemma 模型卡：300M 参数轻量文本嵌入模型

报告介绍 EmbeddingGemma，一个基于 Gemma 3（T5Gemma 初始化）的 300M 参数开源嵌入模型，输入上下文最长 2K，输出 768 维向量，并可通过 Matryoshka Representation Learning 截断为 512、256 或 128 维后重新归一化。训练数据约 3200 亿 token，涵盖 100 多种语言的网页文档、代码与技术文档以及面向检索、分类、情感分析等任务的合成数据，预处理包括 CSAM 过滤、敏感个人信息过滤和质量安全筛选。评测显示全精度 checkpoint 在 MTEB Multilingual v2 768d 任务均值 61.15，English v2 768d 69.67，Code v1 768d 68.76；QAT 量化版本（Q8_0、Q4_0、混合精度）性能仅轻微下降，如 Multilingual v2 Q8_0 768d 为 60.93。报告还给出检索、问答、事实核查、分类、聚类、语义相似度和代码检索等用例的推荐 prompt 格式。

**阅读价值：**适合需要在手机、笔记本等资源受限设备本地部署嵌入模型的开发者，可直接按报告中的 prompt 模板配置检索、分类或聚类任务，并依据量化评测表选择 Q4_0 或 Q8_0 checkpoint 权衡体积与精度。

**证据与限制：**数据为官方模型卡自报，基准分数基于 MTEB 特定版本数据集，实际任务表现可能不同；报告明确指出训练数据偏差与覆盖范围会影响能力，模型可能难以处理细微语义、讽刺或比喻表达，语义相似度用途不适用于检索场景。

[原文](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
