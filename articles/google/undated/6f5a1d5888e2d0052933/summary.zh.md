---
article_id: 6f5a1d5888e2d0052933
source_content_hash: bb43ae339d05aed9a72803e898da2af5d053bcdffa311019dab9737332fb71de
generated_at: '2026-11-16T15:48:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb43ae339d05aed9a728
source_anchor: 'PaliGemma 2 is an update of the [PaliGemma](https://arxiv.org/abs/2407.07726)

  vision-language model (VLM) which incorporates the capabilities of the'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:37+00:00'
  source_content_hash: bb43ae339d05aed9a72803e898da2af5d053bcdffa311019dab9737332fb71de
  reading_scope: full_text
---

# PaliGemma 2 模型卡：融合 Gemma 2 的开放视觉语言模型技术报告

该报告介绍 PaliGemma 2，是 PaliGemma 视觉语言模型（VLM）的更新版本，结合 Gemma 2 语言模型能力。架构由 Transformer 解码器（2B、9B、27B 参数）和 SigLIP-So400m/14 图像编码器组成，遵循 PaLI-3 训练方案，支持图像加文本输入、文本输出，覆盖多语言。预训练数据以 WebLI 为主，配合 CC3M-35L、VQ²A-CC3M-35L/VQG-CC3M-35L、OpenImages 和 WIT，并经过色情图像、文本安全、毒性（Perspective API）、个人信息（Cloud DLP API）等过滤。训练使用 TPUv5e，基于 JAX、Flax、TFDS 和 big_vision。评测在约四十个学术基准上进行任务级微调，报告按 224/448 分辨率与 3B/10B/28B 规模划分的结果，例如 448-28B 在 DocVQA (val) 为 76.1、TextVQA (val) 为 76.2、ScienceQA 为 98.6；另有表格识别、OCR 及放射报告类附加基准结果。安全评测包括人工评估与 FairFace 数据集上用 Perspective API（阈值 0.8）测毒性等指标。模型主要面向微调用途，非多轮对话式设计。

**阅读价值：**帮助开发者和研究者了解 PaliGemma 2 的架构、数据来源与过滤流程，并按任务和分辨率/规模查表选择合适模型配置；报告的微调与推理代码发布在 big_vision GitHub 仓库，可直接用于视觉语言任务微调实验。

**证据与限制：**该模型主要作为微调基础模型设计，开箱即用或零样本性能可能落后于面向通用用途的模型；继承 Gemma 2 局限，如开放性复杂任务、细微语义和常识推理能力不足，可能生成错误或过时的事实陈述；仅支持单轮图文输入，不是多轮聊天机器人；评测基准均不属于预训练数据，结果为任务微调后表现，不代表通用能力。

[原文](https://ai.google.dev/gemma/docs/paligemma/model-card-2)
