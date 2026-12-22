---
article_id: 874ceff9219dec464665
source_content_hash: 9f0db84aca46d94a584d30f4cfc31dc08b335339f97c48f7a65976fb3297574f
generated_at: '2026-12-22T06:21:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9f0db84aca46d94a584d
source_anchor: first summarizes individual interactions, then summarizes the summaries
  to provide a high-level overview
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:21:57+00:00'
  source_content_hash: 9f0db84aca46d94a584d30f4cfc31dc08b335339f97c48f7a65976fb3297574f
  reading_scope: full_text
---

# 用分层摘要监控 AI 计算机使用能力

博客介绍 Anthropic 为监控计算机使用（computer use）能力而开发的分层摘要方法：先用 LLM 将每条交互（可达数十万 token 的文本和图像）压缩为几百 token 的交互摘要，再将单个用户的摘要聚合生成使用报告，并结合危害分级分类进行人工审查分流。摘要还会主动标记未在规范中明确列出 but 明显有害的行为，例如系统曾标记购买爆炸物前体的尝试。内部评估显示 Claude 3.5 Sonnet (new) 生成的摘要 96% 被评为足以判断危害的准确度、98% 足够完整。

**阅读价值：**可用于了解如何在传统分类器之外设计聚合层面的 AI 滥用监测方案：包括两阶段摘要流程、摘要结构化设计（用户意图、现实结果、引用代表性交互）、人机结合的审查工作流，以及摘要质量评估的四点量表方法。

**证据与限制：**这是 Anthropic 2025 年发布的早期研究，方法仍在改进中；摘要准确性与使用级分类效果依赖内部团队人工评估和针对其业务的 prompt 工程调优，未提供外部可复现的评估细节。使用级摘要质量难以量化，主要凭人工确认；实际监测发现的最大危害仅为有限的市场平台广告垃圾行为。

[原文](https://alignment.anthropic.com/2025/summarization-for-monitoring)
