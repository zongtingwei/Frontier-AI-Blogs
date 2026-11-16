---
article_id: 2d3d2405d7d96c55481f
source_content_hash: 8b218e97b57740543e2f4206516d47afed874422a8010230f3da6b3a73d17fd4
generated_at: '2026-11-16T15:49:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8b218e97b57740543e2f
source_anchor: may exhibit some of the general limitations of foundation models, such
  as hallucinations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:26+00:00'
  source_content_hash: 8b218e97b57740543e2f4206516d47afed874422a8010230f3da6b3a73d17fd4
  reading_scope: full_text
---

# Gemini 3.7 Flash 模型卡：多模态与安全评测报告

该报告为 Gemini 3.7 Flash 的官方模型卡，发布于2026年8月。报告介绍该模型是 Gemini 3 家族的迭代版本，基于 Gemini 3.6 Flash，核心改进包括推理基础算法优化和对 agentic 视频理解的支持，并支持可自定义的 thinking 配置以权衡质量、成本与延迟。模型输入支持文本、图像、音频和视频，上下文窗口最高1M token，输出为64K token 文本；经由 Gemini App、Gemini API、Google AI Studio 等渠道分发。评测覆盖推理、编码、agentic 工具使用、多模态、多语言和长上下文基准。安全方面，自动化评测显示其相对 Gemini 3.6 Flash 表现相近：文本到文本安全 +1.17pp（越低越好）、多语言安全 -0.48pp、语气 -0.47pp（越高越好）、无理拒绝 +0.84pp（越低越好）。人工红队测试确认儿童安全达到发布阈值，相比 Gemini 3.6 Flash 安全表现相近或更好。在 Frontier Safety Framework（2026年4月版）评估中，模型未达到任何 tracked 或 critical 能力水平，但 CBRN 的 Uplift Level 1 CCL 与网络安全 CCL 达到警戒阈值。已知限制包括幻觉、知识截止日期为2026年3月（部分领域为2025年1月），以及偶发的响应缓慢或超时。

**阅读价值：**可用于了解该模型的输入输出规格、分发渠道、基准评测范围、自动化安全评测具体数值，以及 Frontier Safety Framework 各领域（CBRN、网络安全、有害操纵、ML R&D）的评估结论，为选用模型和理解其安全边界提供官方依据。

**证据与限制：**训练数据、架构与硬件细节均指向 Gemini 3.6 Flash 模型卡，本报告未给出具体说明；第5页基准评测结果表格在文本中未包含具体数值；安全评测为自动化评测而非人工或红队评估，且因评测集更新与此前模型卡数值不可直接比较；红队测试仅与 Gemini 3.1 Pro 对比；知识截止日期限制模型对后续事件的了解。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-7-Flash-Model-Card.pdf)
