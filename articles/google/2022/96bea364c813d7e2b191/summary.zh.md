---
article_id: 96bea364c813d7e2b191
source_content_hash: 3b35cbd7b4722b41a2d7482036c59ac8e6f0c60ab42edaf5b6a7814331377c73
generated_at: '2026-11-16T11:30:58+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3b35cbd7b4722b41a2d7
source_anchor: human moderators can correct more than 80% of the mistakes the AI might
  otherwise have made
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:57+00:00'
  source_content_hash: 3b35cbd7b4722b41a2d7482036c59ac8e6f0c60ab42edaf5b6a7814331377c73
  reading_scope: full_text
---

# AI如何识别不确定性并交由人工复核

博客通过皮肤病影像和内容审核两个案例解释AI如何识别训练分布之外的输入。皮肤病研究关注与已知类别差异细微的近分布外样本，让模型在不熟悉的情况下转交专家；Perspective研究则训练系统标记不确定评论，优先交给人工审核，官方报告这种安排可让审核者纠正AI原本可能产生的超过80%的错误。文章将识别不确定性、避免猜测和人工转介视为安全流程的一部分。

**阅读价值：**为设计模型拒答、异常输入识别和人工复核队列提供思路，尤其适用于错误可能影响后续决策的场景。

**证据与限制：**超过80%的纠错结果针对所述Perspective研究，不能推广为所有模型或医疗任务的表现。博客未提供皮肤病检测的量化指标、复核工作量或完整评估条件，也未证明能消除全部风险。

[原文](https://blog.google/innovation-and-ai/technology/health/ask-a-techspert-what-does-ai-do-when-it-doesnt-know)
