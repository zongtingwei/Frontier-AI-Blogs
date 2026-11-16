---
article_id: ab76950ff0fbdac64bb2
source_content_hash: 0941a6194d3c36ea065ae606190431d5a363eacaefffce13db1128997b672dcd
generated_at: '2026-11-16T15:48:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0941a6194d3c36ea065a
source_anchor: is cost-efficient and fast, optimized for high-volume, latency-sensitive
  tasks like translation and classification
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:20+00:00'
  source_content_hash: 0941a6194d3c36ea065ae606190431d5a363eacaefffce13db1128997b672dcd
  reading_scope: full_text
---

# Gemini 2.5 Flash-Lite 模型卡

该报告为 Gemini 2.5 Flash-Lite 的官方 Model Card（2025年9月26日发布）。模型属于可开关思考的混合推理家族，采用稀疏 MoE 架构与原生多模态支持，输入支持文本、图像、音频和视频，上下文窗口 1M token，输出 64K token，定位为高吞吐、低延迟、低成本任务（如翻译与分类）。训练使用 TPU、JAX 和 ML Pathways，数据包括公开网页、代码、图像、音频与视频，经去重、安全和质量过滤。评测显示全面优于 2.0 Flash-Lite：如 SWE-Bench Verified 单次尝试 31.6%（思考模式 27.6%）、GPQA diamond 64.6%-71.7%、LiveCodeBench v5 最高 58.4%。2025年9月25日推出的 Preview (09-2025) 版本在指令遵循、简洁性、多模态和翻译上有改进。安全性方面经人工与自动红队测试，主要安全局限为语气偏说教。

**阅读价值：**帮助开发者快速了解该模型的能力边界、基准分数与适用场景，为在高并发、低延迟应用中选型提供依据；安全评测结果与已知局限可用于风险评估和部署决策参考。

**证据与限制：**评测分数基于特定设置（如 pass@1、AI Studio API 默认采样），Aider 结果因设置差异与官方排行榜不可直接比较；部分基准来自第三方排行榜；评测流程较此前模型卡有更新，结果不与旧模型卡直接可比。Frontier Safety 评估借用 Gemini 2.5 Pro Preview 的结果而非对 Flash-Lite 直接评测；安全评测为自动评估，非人工评估或红队测试。知识截止日期为2025年1月。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Lite-Model-Card.pdf)
