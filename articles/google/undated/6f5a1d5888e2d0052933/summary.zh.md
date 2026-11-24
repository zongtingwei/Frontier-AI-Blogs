---
article_id: 6f5a1d5888e2d0052933
source_content_hash: 60a3c7759488ce7767b2bc7d8d88f5141fedfdfec52d27a2e5881e17e71d244e
generated_at: '2026-11-24T06:26:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 60a3c7759488ce7767b2
source_anchor: It is designed for class-leading fine-tune performance on a wide range
  of vision-language tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:01+00:00'
  source_content_hash: 60a3c7759488ce7767b2bc7d8d88f5141fedfdfec52d27a2e5881e17e71d244e
  reading_scope: full_text
---

# PaliGemma 2 模型卡：基于 Gemma 2 的视觉语言模型报告

报告介绍 PaliGemma 2，一个整合 Gemma 2 语言模型能力的视觉语言模型（VLM）家族，由 Transformer 解码器（2B/9B/27B 三种规模）与 SigLIP-So400m/14 图像编码器组成，沿 PaLI-3 配方训练。输入为图像加文本，输出为文本（如图说、答案、边界框坐标或分割码字），支持多语言。预训练数据包括 WebLI、CC3M-35L、VQ²A-CC3M-35L/VQG-CC3M-35L、OpenImages 和 WIT，并经色情内容、文本安全、毒性（Perspective API）与个人信息（Cloud DLP API）等多重过滤；训练硬件为 TPUv5e，软件栈为 JAX、Flax、TFDS 和 big_vision。评测对预训练模型在各学术任务上微调（并另训 mix 模型），报告 224/448 分辨率下 3B/10B/28B 的结果，评测集图像已从预训练数据中显式移除。代表性结果包括 448-28B 的 DocVQA 76.1、ChartQA(avg) 85.1、TextVQA 76.2，以及 AI2D 84.6、ScienceQA 98.6。安全评估使用 FairFace 数据集加 Perspective API（阈值 0.8），各子群体毒性最高值多在 0.19%–0.39% 之间。

**阅读价值：**为微调 PaliGemma 2 的开发者和研究者提供模型架构、训练数据构成、分辨率与规模选择依据以及各任务基准分数；文档级、图表和 OCR 类任务（DocVQA、ChartQA、ST-VQA）在高分辨率下提升明显，可据此选择模型尺寸与输入分辨率；附带的微调与推理代码位于 big_vision 仓库。

**证据与限制：**模型定位为面向微调的通用预训练模型，开箱即用或零样本表现可能落后于通用对话型模型；仅支持单轮图像加文本输入，不是多轮聊天机器人；继承 Gemma 2 的局限，如复杂开放式任务、常识推理和事实准确性方面存在困难；人类偏见评估使用感知属性，基准分数仅在各自数据集上有意义；报告未给出部分任务（如视频类基准）在 28B 规模下的结果。

[原文](https://ai.google.dev/gemma/docs/paligemma/model-card-2)
