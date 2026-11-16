---
article_id: 5812cbfe05b992a4ee0f
source_content_hash: fae576476a68579ca27d4f5575a7bd617e1d108bddebf52dd72f84014374d7bb
generated_at: '2026-11-16T15:48:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fae576476a68579ca27d
source_anchor: Gemini 3 Flash significantly outperforms Gemini 2.5 Pro across a range
  of benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:50+00:00'
  source_content_hash: fae576476a68579ca27d4f5575a7bd617e1d108bddebf52dd72f84014374d7bb
  reading_scope: full_text
---

# Gemini 3 Flash 模型卡：基于 Gemini 3 Pro 的多模态推理模型

该报告介绍 Gemini 3 Flash，官方称其为 Gemini 3 系列中基于 Gemini 3 Pro 推理基础构建的原生多模态推理模型，提供思考档位以调节质量、成本与延迟的权衡。模型输入支持文本、图像、音频和视频，上下文窗口最高 1M token，输出为 64K token 文本；训练使用 Google TPU 及 JAX 和 ML Pathways。评测覆盖推理、多模态、智能体工具使用、多语言和长上下文等基准，报告称 Gemini 3 Flash 在需要更强推理和多模态能力的多项基准上显著优于 Gemini 2.5 Pro（结果截至 2025 年 12 月）。安全方面，自动化评测显示相比 Gemini 2.5 Flash：文本安全 -3.1%、多语言安全 +0.1%（non-egregious）、图像安全 -2.3%、语气 +3.8%、不合理拒绝 -10.4%；人工复核认为安全下降大多为误报或非严重内容。儿童安全红队满足上线阈值，未发现严重问题。前沿安全评估引用 Gemini 3 Pro 的结果，认为 Flash 能力更低，不太可能达到任何关键能力水平（CCL），据此判定可部署。训练数据、架构细节、已知限制和可接受使用均指向 Gemini 3 Pro 模型卡。

**阅读价值：**用于了解 Gemini 3 Flash 的输入输出规格、与 2.5 Pro/2.5 Flash 的性能与安全对比、适用场景（智能体工作流、日常编码、推理规划、多模态分析）以及部署决策依据；需要更多数据或评测细节时，可按报告指引查阅 Gemini 3 Pro 模型卡和官方评测方法页面。

**证据与限制：**报告未提供具体基准分数表内容，性能对比以定性描述为主；训练数据与已知限制均转引 Gemini 3 Pro 模型卡，本卡未展开；安全评测为自动化评测而非人工评测或红队打分，且使用改进后的评测集，与此前模型卡结果不可直接比较；前沿安全结论是从 Gemini 3 Pro 推断而来，并非对 Flash 的直接评估；报告发布于 2025 年 12 月，反映当时状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf)
