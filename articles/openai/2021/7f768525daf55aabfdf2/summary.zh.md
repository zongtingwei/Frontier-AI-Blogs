---
article_id: 7f768525daf55aabfdf2
source_content_hash: 01a54fdb774a7494ee93db1741ed5270140c36a8f9851dc1ec9c85dd075dfde7
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: Our model works by first summarizing small sections of a book
validation: schema, Chinese text, exact source anchor, source version
---

# 利用人类反馈生成整本书的摘要

研究将整书摘要递归拆解为短段摘要及更高层摘要，并结合人类反馈微调 GPT‑3，使评估者借助局部摘要审查长篇输出。官方报告，最佳模型获得读过原书的评估者 6/7 分的比例为 5%，获得 5/7 分的比例为 15%，并在 BookSum 整书摘要任务上取得当时最佳结果，其摘要也可支持 NarrativeQA 问答。

**阅读价值：**为长文分层摘要及可扩展人工监督提供方法参考，尤其适合研究如何追溯摘要内容、降低直接通读原文的评估负担。

**证据与限制：**达到接近人工摘要平均质量的高评分仅占少数，不能表述为整体达到人类水平；整书摘要结果也不构成通用 AI 对齐问题已解决的证据。

[原文](https://openai.com/index/summarizing-books)
