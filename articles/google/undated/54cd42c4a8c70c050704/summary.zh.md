---
article_id: 54cd42c4a8c70c050704
source_content_hash: e4dac172838db7231103791c45468c2db6ddc5ae37e283e8c58ac86512ea4d1e
generated_at: '2026-11-16T15:49:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e4dac172838db7231103
source_anchor: outperformed Gemini 1.5 Pro on key benchmarks, at twice the speed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:02+00:00'
  source_content_hash: e4dac172838db7231103791c45468c2db6ddc5ae37e283e8c58ac86512ea4d1e
  reading_scope: full_text
---

# Gemini 2.0 Flash 模型卡：多模态能力、基准成绩与安全评估报告

报告介绍 Gemini 2.0 Flash，为 Gemini 2.0 系列中基于稀疏 Mixture-of-Experts Transformer 架构的原生多模态模型，改进自 Gemini 1.5 Flash。输入支持文本、图像、音频和视频，上下文窗口为 1,048,576 token，输出为 8,192 token 的文本，图像输出在当时属实验性功能。预训练数据涵盖公开网页文档、代码、图像、音频和视频，后训练使用经审核的指令微调数据及人类偏好与工具使用数据，并经过去重、安全和质量过滤；训练使用 Google TPU、JAX 和 ML Pathways。基准评测显示，Gemini 2.0 Flash（GA）在 MMLU-Pro 达 77.6%、GPQA diamond 达 60.1%、MATH 达 90.9%、HiddenMath 达 63.5%，在多数质量基准上超过 Gemini 1.5 Pro 且速度约为其两倍；长上下文 MRCR（1M）为 70.5%，低于 1.5 Pro 的 82.6%。安全方面，与 Gemini 1.5 Pro 002 相比，文本到文本安全违规率下降 1.0%，图像到文本安全上升 1.5%，指令跟随持平；保障评估发现 2.0 系列在多数模态违规率低于 1.5 Pro，但图像到文本内容政策有小幅回退。主要安全局限为过度拒绝和语气问题。

**阅读价值：**可用于了解该模型当时的输入输出规格、架构、各能力基准具体分数和安全评估方法与结果，帮助开发者判断其是否适合低延迟实时流式、多模态理解和智能体应用，以及作为从 1.5 Flash 或 1.5 Pro 升级的参考依据。

**证据与限制：**评测结果为报告发布时（2025年4月15日）的自报基准数据，属于 Google 自报的模型对比，非第三方复核；安全评分为自动化评测结果，非人工评估或红队测试；知识截止日期为 2024 年 6 月；模型存在幻觉、因果理解、复杂逻辑演绎和反事实推理等基础模型常见局限；图像输出在报告发布时为实验性功能。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf)
