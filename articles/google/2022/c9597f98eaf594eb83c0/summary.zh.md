---
article_id: c9597f98eaf594eb83c0
source_content_hash: 69f2f6abced9d216308e38da1ab4785270352f27b499aba3c1e094b42e2135d5
generated_at: '2026-11-16T11:06:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 69f2f6abced9d216308e
source_anchor: 14 years of time-stamped news articles
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:32+00:00'
  source_content_hash: 69f2f6abced9d216308e38da1ab4785270352f27b499aba3c1e094b42e2135d5
  reading_scope: full_text
---

# 动态语言理解：参数与半参数模型对新知识的适应（StreamingQA 等两项工作）

DeepMind 博客介绍两项工作：StreamingQA 基准基于 14 年带时间戳的新闻文章构建人类撰写与自动生成的问题，研究参数式和检索增强的半参数问答模型如何适应新知识。结果显示参数模型可在不完整重训的情况下更新并避免灾难性遗忘；半参数模型通过向检索库加入新文章可快速适应，但底层语言模型过时的模型表现不如重训后的模型。另一工作用少样本提示将大语言模型与 Google Search 结合做开放域问答，无需微调或新增参数，基于网络的模型在开放域问答上超过同等甚至更大规模的闭卷模型。

**阅读价值：**为评估语言模型的时间泛化与知识更新提供新基准和方法思路：StreamingQA 适合测试问答模型随时间的知识适应；少样本加检索的方案无需微调即可套用于多种语言模型。

**证据与限制：**结论基于新闻语料和当时的模型设置；少样本检索方案的效果依赖 Google Search 的检索质量，且为博客期报告的结果；“过时模型表现较差”等发现针对所测模型架构，外推需谨慎。

[原文](https://deepmind.google/blog/dynamic-language-understanding-adaptation-to-new-knowledge-in-parametric-and-semi-parametric-models)
