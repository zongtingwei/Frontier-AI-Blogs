---
article_id: 3c62359064baa28a7743
source_content_hash: e73358ecee6d7883252cdfb1210f09767707692d851bedca1c67ae7fd127600f
generated_at: '2026-11-13T15:47:47+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: e73358ecee6d7883252c
source_anchor: No training or fine-tuning was performed for any of these results.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:46+00:00'
  source_content_hash: e73358ecee6d7883252cdfb1210f09767707692d851bedca1c67ae7fd127600f
---

# GPT-2 报告：语言建模中的无监督多任务学习

报告研究仅靠语言建模目标能否学会多种任务，使用 Reddit 外链筛选、去重和清理后的 WebText，包含略多于800万篇文档、40 GB文本，并排除维基百科；比较四种规模的 Transformer，最大 GPT-2 约15亿参数，采用字节级 BPE 与1024 token上下文，通过文本提示或上下文示例触发任务，无需任务专属参数更新。官方报告其在八个语言建模数据集中的七个达到当时最佳结果，CoQA 开发集为55 F1，达到或超过四个监督基线中的三个，LAMBADA 加停用词过滤后准确率为63.24%，但摘要 ROUGE 综合分仅略高于随机选三句，英译法和法译英分别为5与11.5 BLEU，Natural Questions 精确匹配率仅4.1%。报告用8-gram重叠检查训练与评测数据，估计文档重叠使 CoQA 增益约0.5至1.0 F1，并发现重复文本记忆现象；结果支持模型容量增大有助于任务迁移，但摘要会混淆细节、任务表现差异明显，作者明确认为当时零样本能力仍远未达到实用水平。

**阅读价值：**可用于理解语言建模如何通过提示和自然出现的示例迁移到多任务，并参考其模型规模对照、任务级指标及训练评测重叠审计方法，区分语言流畅性与实际任务准确性。

**证据与限制：**报告中的“零样本”指不进行任务专属训练或参数修改，翻译和事实问答仍在上下文提供示例。部分评测使用反分词处理或输出过滤，数据重叠分析不能排除所有近重复影响；Winograd 仅273题，生成样例也不能替代可靠性评估。

[原文](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
