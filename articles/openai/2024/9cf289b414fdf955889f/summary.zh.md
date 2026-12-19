---
article_id: 9cf289b414fdf955889f
source_content_hash: c2ccba2393526b39a04de6ec0ce2be2bb1a426ad50f41a2d09ffa1d80a19ef39
generated_at: '2026-12-19T06:32:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c2ccba2393526b39a04d
source_anchor: directly teaches reasoning LLMs the text of human-written and interpretable
  safety specifications
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:46+00:00'
  source_content_hash: c2ccba2393526b39a04de6ec0ce2be2bb1a426ad50f41a2d09ffa1d80a19ef39
  reading_scope: full_text
---

# OpenAI 审慎对齐：通过推理提升 o 系列模型安全性

博客介绍 OpenAI 为 o 系列模型提出的审慎对齐（deliberative alignment）训练方法：直接让模型学习人类撰写的安全规范文本，并在推理时通过思维链引用相关安全政策后再作答。训练流程为先训练仅注重帮助性的基座模型，再自动生成引用规范的思维链数据进行 SFT，随后用可访问安全政策的奖励模型做强化学习，全程不需人工标注的思维链或答案。官方报告称 o1 在 StrongREJECT、XSTest 等内外部安全基准上优于 GPT‑4o、Claude 3.5 Sonnet 和 Gemini 1.5 Pro，在减少有害回答与避免过度拒绝两方面同时改善。

**阅读价值：**可用于了解一种无需人工标注 CoT 的安全对齐训练流程：包括规范文本直接教学、系统提示插入后移除的数据构造方式，以及 SFT 与基于政策的奖励模型 RL 两个阶段，适合设计基于规范推理的安全训练方案时参考。

**证据与限制：**结果基于博客发布时的官方内部与外部基准评测及图示示例，属模型提供方的自报数据；在分布外场景的泛化结论来自其报告的评测，实际部署效果与长期鲁棒性未在文中给出独立验证。

[原文](https://openai.com/index/deliberative-alignment)
