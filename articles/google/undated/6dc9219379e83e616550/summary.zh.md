---
article_id: 6dc9219379e83e616550
source_content_hash: ff57c5ce3fd47300f8d6ddea55e13e9f1a5cf7f70bea43d8ca39f0aee7c3a195
generated_at: '2026-11-24T06:26:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff57c5ce3fd47300f8d6
source_anchor: PaliGemma is a versatile and lightweight vision-language model (VLM)
  inspired by
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:16+00:00'
  source_content_hash: ff57c5ce3fd47300f8d6ddea55e13e9f1a5cf7f70bea43d8ca39f0aee7c3a195
  reading_scope: full_text
---

# PaliGemma 1 模型报告：30亿参数视觉语言模型

报告介绍 PaliGemma，一个受 PaLI-3 启发、基于 SigLIP-So400m/14 图像编码器与 Gemma-2B 文本解码器组合的视觉语言模型，总参数量30亿。模型以图像和文本为输入、生成文本输出，预训练数据包括 WebLI、CC3M-35L、VQ²A-CC3M-35L/VQG-CC3M-35L、OpenImages 和 WIT，并对 WebLI 进行色情图像、文本安全、毒性（Perspective API）、个人信息（Cloud DLP API）等过滤。训练使用 TPUv5e 硬件及 JAX、Flax、TFDS 和 big_vision 软件栈。评测采用在学术基准上微调的方式，涵盖图像描述、视觉问答、文本阅读、目标检测与分割等任务：如 VQAv2 85.64（448分辨率）、TextVQA 76.48（896）、DocVQA ANLS 84.77（896）、RefCOCO MIoU 76.94（896）、ScienceQA 95.93（448）等；文档类任务（DocVQA、Infographic VQA）从224到896分辨率提升明显。安全评测包括内部红队测试和 FairFace 数据集图像描述的毒性检测，各子群最大毒性不超过0.17%。报告明确该模型定位为微调基础模型，零样本性能可能落后于通用模型，且不支持多轮对话。

**阅读价值：**可据此了解 PaliGemma 的架构组成、预训练数据构成与数据过滤流程，以及各任务在不同分辨率（224/448/896）下的微调基准成绩，便于选择合适分辨率和判断哪些任务（尤其文档与 OCR 类）受益于高分辨率输入；报告还给出安全评测方法和使用限制，可用于模型选型与微调决策。

**证据与限制：**结果均为在单个任务或任务混合上微调后的学术基准成绩，评测数据集图像已从预训练数据中显式移除，不代表零样本能力；成绩依赖具体分辨率，224分辨率下文档类任务明显较弱；模型非多轮聊天机器人，仅支持单轮图像加文本输入；基准指标为官方报告数字，实际应用效果需自行验证。

[原文](https://ai.google.dev/gemma/docs/paligemma/model-card)
