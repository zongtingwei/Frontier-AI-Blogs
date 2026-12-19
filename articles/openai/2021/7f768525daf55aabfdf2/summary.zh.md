---
article_id: 7f768525daf55aabfdf2
source_content_hash: e851e559a45f7149f845cf7f977972f4312792188bb29a62dde01c3b70f09f1a
generated_at: '2026-12-19T06:33:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e851e559a45f7149f845
source_anchor: it achieves a 6/7 rating (similar to the average human-written summary)
  from humans who have read the book
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:21+00:00'
  source_content_hash: e851e559a45f7149f845cf7f977972f4312792188bb29a62dde01c3b70f09f1a
  reading_scope: full_text
---

# 基于人类反馈的整本书摘要：递归任务分解与对齐研究

OpenAI 将 GPT-3 微调为书籍摘要模型：先对小节生成摘要，再逐层汇总为更高层摘要。人类评估中，读过原书的读者在 5% 的情况下给 6/7 分（接近人类平均水平），15% 的情况下给 5/7 分；模型在 BookSum 数据集上取得当时最好的书籍摘要结果，其摘要供零样本问答模型在 NarrativeQA 上获得有竞争力的成绩。方法结合人类反馈强化学习与递归任务分解，使评估更快、过程可追溯，且不受模型上下文长度限制。

**阅读价值：**了解长文本摘要的分层生成流程与评估方式，以及如何借助递归分解缓解人类监督整本书输出的难题，可作为对齐研究（scalable alignment）的案例参考。

**证据与限制：**结果基于 OpenAI 当时发布的博客与论文（arXiv:2109.10862）；示例书籍来自公版书且属于 GPT-3 预训练数据，论文仅在模型未见过的书籍上另行评测。质量分数来自少量人工评估（5% 和 15%），不等于普遍表现。

[原文](https://openai.com/index/summarizing-books)
