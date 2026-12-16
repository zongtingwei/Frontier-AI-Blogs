---
article_id: e9167e656930e3f1b732
source_content_hash: 98113bfb1eb4b69a2a4e0b63146fe49cd8d4d5b25da03ed9384e3ca6152da512
generated_at: '2026-12-16T03:46:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 98113bfb1eb4b69a2a4e
source_anchor: we estimate that ~30% of SWE-bench Pro tasks are broken
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:46:12+00:00'
  source_content_hash: 98113bfb1eb4b69a2a4e0b63146fe49cd8d4d5b25da03ed9384e3ca6152da512
  reading_scope: full_text
---

# OpenAI 审计 SWE-Bench Pro：约30%任务存在缺陷

OpenAI 对编码基准 SWE-Bench Pro 公共731任务集进行审计，用自动化流水线初筛出286个疑似缺陷任务，再由基于 Codex 的调查代理复核并辅以5名资深工程师的人类标注。结果代理流水线标记200个（27.4%）缺陷任务，人类标注识别249个（34.1%），官方估计约30%任务存在问题，主要类别为过严测试、提示欠明确、低覆盖测试和误导性提示。OpenAI 由此撤回此前改用 SWE-Bench Pro 的建议。

**阅读价值：**为解读 SWE-Bench Pro 上各模型的通过率提供了质疑依据，也展示了用代理辅助审计大规模检查基准数据质量的可复用流程，适合评测设计者参考其问题分类和方法。

**证据与限制：**审计针对 SWE-Bench Pro 公共731任务集，覆盖检查集中于初筛标记的子集，非全量逐条人工复核；结论是博客对当时数据集的评估，代理与人类标注在类别归属上有分歧（重叠74%），且不能直接推断其他基准或其他时间点的任务质量。

[原文](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
