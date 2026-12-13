---
article_id: 34508b0b103bf74b414e
source_content_hash: 77499d91703de18f2b8a7882c5a40ca05e2d2c82f32ec1116e50cb312177bde5
generated_at: '2026-12-13T12:38:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 77499d91703de18f2b8a
source_anchor: a quantitative case study on two techniques that can improve Claude’s
  recall over long contexts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:25+00:00'
  source_content_hash: 77499d91703de18f2b8a7882c5a40ca05e2d2c82f32ec1116e50cb312177bde5
  reading_scope: full_text
---

# Prompt engineering for Claude 长上下文召回：博客介绍两种提示技术

博客介绍针对 Claude 100K token 上下文窗口的定量实验，测试两种提升长文档问答召回的提示技术：先让模型在 scratchpad 中提取与问题相关的原文引句，再作答；以及在提示中加入若干取自文档其他部分的正确问答示例。实验用 2023 年 7 月 13 日（晚于训练截止）的政府公报拼接成 75K/95K token 文档，由 Claude Instant 1.2 自生成选择题测试。结果显示 scratchpad 引句在所有对比中均有帮助，上下文相关示例越多越好，通用知识示例无效；Claude 2 基线准确率从 0.939 提升到 0.961，错误减少 36%。

**阅读价值：**为长文档问答提供可直接套用的提示工程做法：使用 scratchpad 引句、动态选择同文档示例、把指令放在提示末尾；文中实验代码在 Anthropic Cookbook 中可复现。

**证据与限制：**结论基于官方自建的“randomized collage”选择题评测，材料为一份政府公报，模型为 Claude Instant 1.2 与 Claude 2（当时版本）；测试文档为拼接片段而非真实完整文档；文档末尾段落加示例后性能可能下降，结果不代表其他文档类型或今天模型版本的通用表现。

[原文](https://www.anthropic.com/news/prompting-long-context)
