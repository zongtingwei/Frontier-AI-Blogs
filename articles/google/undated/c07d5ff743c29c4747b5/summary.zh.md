---
article_id: c07d5ff743c29c4747b5
source_content_hash: 7fdef15b0aea9aa362dc10f88f2455ca8e461e26c747212b6ca335dbe57835ac
generated_at: '2026-11-16T15:47:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7fdef15b0aea9aa362dc
source_anchor: advances the state of the art in 30 of 32 of these benchmarks — notably
  being the first model to achieve
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:47+00:00'
  source_content_hash: 7fdef15b0aea9aa362dc10f88f2455ca8e461e26c747212b6ca335dbe57835ac
  reading_scope: full_text
---

# Gemini 1.0 技术报告：多模态模型家族 Ultra、Pro 与 Nano

报告介绍 Google 的 Gemini 1.0 多模态模型家族，基于 Transformer 解码器，支持 32K 上下文，在图像、音频、视频与文本数据上联合预训练，分为 Ultra（高复杂度任务）、Pro（性能与部署平衡）和 Nano（1.8B/3.25B，经蒸馏与 4-bit 量化用于端侧）三个规模。训练使用 TPUv4/TPUv5e，通过内存冗余副本与确定性基础设施将最大训练任务的 goodput 从 85% 提升到 97%。评测显示 Gemini Ultra 在 32 个基准中的 30 个上刷新当时最优，MMLU 达 90.04%（经不确定性路由的思维链采样），为首个人类专家水平模型；MMMU 得分 62.4%，在 9 个图像理解、6 个视频理解与 5 个语音基准上均为当时最优。后训练包括 SFT、奖励模型与 RLHF，区分面向 Gemini/Gemini Advanced 的 Apps 变体与面向 AI Studio 和 Cloud Vertex AI 的 API 变体；报告还覆盖事实性缓解、指令跟随、工具使用、多语言（WMT23 平均 BLEURT 74.4）以及影响评估、安全政策、红队测试与危险能力评估等负责任部署流程。

**阅读价值：**可用于了解 Gemini 1.0 三个模型规模的定位与架构、大规模 TPU 训练基础设施与 goodput 优化方法、各模态基准的具体得分与评测设置（含提示方式与数据去污染处理），以及 Google 当时的后训练与安全评估流程，可作为模型卡与技术报告写作的参照。

**证据与限制：**结果为 Google 自报评测数据，部分对比为 2023 年 11 月通过 API 自行收集，部分基准存在数据污染问题（报告承认 HellaSwag 受训练数据影响，故仅报告去污染 10-shot 结果）；MMLU 高分依赖特定的不确定性路由采样策略；图像基准多数为零样本对比部分经微调的模型，比较条件不完全一致；音频未评测 Ultra；Nano 性能与更大模型差距明显；所有数字反映该报告发布时的模型版本。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)
