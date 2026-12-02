---
article_id: 1b65fa1cddb4024b0069
source_content_hash: cb0707c17e749875286b38705e001667918a2a426b4a8fd584d6c11d5b121136
generated_at: '2026-12-02T01:47:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cb0707c17e749875286b
source_anchor: we describe a scientific citation checking skill, citation-checker,
  for Antigravity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:47:42+00:00'
  source_content_hash: cb0707c17e749875286b38705e001667918a2a426b4a8fd584d6c11d5b121136
  reading_scope: full_text
---

# Antigravity 科学引用核查技能技术报告

报告介绍 Google DeepMind 在 Antigravity 平台上实现的 citation-checker 技能，用于核查科学文献中的引用。系统将验证分解为五个阶段：解析参考文献与归属声明、通过 CrossRef、OpenAlex 和网络搜索级联验证引用是否存在及元数据一致性、检索被引论文全文、用 NLI 逐句核查归属声明是否被原文支持，最后在 citation-check-viewer 侧边界面交互展示属性级元数据对比、声明判定与证据片段。评测方面：在 969 条来自 17 篇 ICLR 2025 论文的引用数据集上，存在性核查（Gemini 4 Argon）达到 90.2% 精确率、70.1% 召回率；归属声明识别（Gemini 4 Carbon）精确率 74.1%、召回率 90.8%；声明核查（Gemini 4 Carbon）精确率 95.1%、召回率 76.2%，准确率 86% 已接近人工标注一致性（85%）。报告强调系统以透明性和人工审查为目的，而非替代人工判断。

**阅读价值：**可用于了解自动化引用核查的工程化实现方式：如何将验证拆为可校准的原子步骤、混合确定性脚本与 LLM 调用的编排设计、防止引文幻觉的级联检索策略，以及三个组件各自的评测数据集构建方法与指标，对构建类似文献审计或事实核查系统有直接参考价值。

**证据与限制：**评测限于 ICLR 2025 论文引用和 OpenAlex 开放获取语料，各学科论文可获取性不同会影响全文核查效果；系统不评估被引文献本身的质量（如引用数、期刊声誉），不处理不同文献结论的综合或文献随时间过时的问题；无法获取全文的引用核查受限；报告给出的性能数据基于特定模型版本和小规模标注数据集，且标注基线（如“是否值得标记”的阈值）依赖具体使用场景。

[原文](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)
