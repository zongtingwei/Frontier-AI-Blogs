---
article_id: 0e2cd12268f543cc8b58
source_content_hash: a169a02bfea8de262432ef82d6e1dd9cb246492aa7d7186457c3959a37d4b310
generated_at: '2026-11-16T15:49:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a169a02bfea8de262432
source_anchor: The knowledge cutoff date for Gemini 3.5 Flash-Lite is March 2026
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:50+00:00'
  source_content_hash: a169a02bfea8de262432ef82d6e1dd9cb246492aa7d7186457c3959a37d4b310
  reading_scope: full_text
---

# Gemini 3.5 Flash-Lite 模型报告

报告介绍 Gemini 3.5 Flash-Lite，称其为 Gemini 3 系列中基于 Gemini 3.1 Flash-Lite 的原生多模态推理模型，主打低成本、低延迟，适用于翻译、分类、高吞吐任务和 agentic 工作流。输入支持文本、图像、音频和视频，上下文窗口最高 1M token，输出上限 64K token。模型于 2026 年 7 月发布，通过 Gemini App、Google AI Studio、Gemini Enterprise Agent Platform 和 Gemini API 分发。报告称模型在推理、编程、agentic、多模态和长上下文等基准上评测，并给出内部自动化安全评测结果：相比 Gemini 3.1 Flash-Lite，文本安全降低 8.14%（越低越好），多语言安全降低 0.92%，图像到文本安全为 0%，语气提升 3.04%，不合理拒绝上升 5.32%。人工红队由独立于开发团队的专家执行，儿童安全达到发布阈值，未发现严重问题。Frontier Safety 评估基于 Gemini 3.1 Pro 的结果推断该模型不太可能达到任何 Critical Capability Levels。已知限制包括幻觉、知识截止日期（部分领域为 2026 年 3 月，部分领域限于 2025 年 1 月）、偶发的延迟或超时，以及越狱抵抗持续改进中。

**阅读价值：**用于了解该模型当时官方报告中的规格、适用场景（高吞吐文档处理、视频推理、编程、agentic 工作流）、安全评测数据与知识截止日期，便于在选型和使用前核对官方披露的能力边界与安全基线。

**证据与限制：**架构、训练数据、硬件软件及详细评测结果均指向 Gemini 3.1 Flash-Lite 或外部网站，报告本身未包含具体基准分数；安全评测为自动化评测而非人工评估或红队，且报告指出新评测方法与此前模型卡结果不可直接比较；Frontier Safety 结论是基于 Gemini 3.1 Pro 结果的推断而非对该模型的直接评估；报告内容反映 2026 年 7 月发布时的状态，产品可用性可能已变化。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Flash-Lite-Model-Card.pdf)
