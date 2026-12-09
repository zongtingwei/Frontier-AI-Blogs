---
article_id: 225ab70506e7a4df5bae
source_content_hash: ab6395c038f99dee3e41be9fd34990a5e23a2c31151cbe110758fea74bd93a7d
generated_at: '2026-11-16T15:49:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab6395c038f99dee3e41
source_anchor: Gemini 3.1 Pro significantly outperforms Gemini 3 Pro across a range
  of benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:32+00:00'
  source_content_hash: ab6395c038f99dee3e41be9fd34990a5e23a2c31151cbe110758fea74bd93a7d
  reading_scope: full_text
---

# Gemini 3.1 Pro 模型卡：模型信息、评测与前沿安全评估

报告介绍 Gemini 3.1 Pro，官方称其为 Gemini 3 系列的下一代迭代，基于 Gemini 3 Pro，支持文本、图像、音频、视频输入，上下文窗口达 1M token，输出为 64K token 文本。模型在推理、多模态、智能体工具使用、多语言和长上下文基准上进行评测，报告称其在多项需要增强推理与多模态能力的基准上显著优于 Gemini 3 Pro，具体分数见官方评测方法页面。安全方面，自动化内容安全、多语言安全、语气和无理拒绝等评测与 Gemini 3.0 Pro 相比变化在 ±0.33% 以内，人工审查确认的下降多为误报或非严重情况；儿童安全评估满足发布门槛。前沿安全框架（FSF）对 Deep Think 模式进行了完整评估：CBRN、有害操纵、机器学习 R&D 和对齐偏差各域均未达到关键能力级别（CCL）告警阈值；网络（cyber）域因 Gemini 3 Pro 曾达阈值而追加测试，模型能力较前代提升并达到告警阈值但未达 CCL，Deep Think 模式在考虑推理成本后表现反而更差。报告指出自动化安全评测结果存在波动，且新评测方法下的结果与旧模型卡不可直接比较。

**阅读价值：**提供该模型的输入输出规格、分发渠道（Gemini App、Vertex AI、AI Studio、Gemini API 等）、适用场景（智能体、高级编程、长上下文与多模态理解、算法开发）以及五大风险域的 FSF 评估结论，可用于评估模型能力边界与部署风险。

**证据与限制：**发布于 2026 年 2 月的官方模型卡，架构、训练数据、硬件等细节均指向 Gemini 3 Pro 模型卡而非本文；基准评测与安全评测均为官方自报，自动化安全评测结果有波动且与旧模型卡不可直接比较；FSF 结论基于 Deep Think 模式的特定测试设置。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Pro-Model-Card.pdf)
