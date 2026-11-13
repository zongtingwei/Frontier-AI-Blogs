---
article_id: dab49f340a8cc889978a
source_content_hash: 2d68e4ef9d809e4dde7da4716990c68a1c60e4fc9d815105c3d4891fd443097d
generated_at: '2026-11-13T15:46:34+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 2d68e4ef9d809e4dde7d
source_anchor: A key limitation of our investigation is that we do not have
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:34+00:00'
  source_content_hash: 2d68e4ef9d809e4dde7da4716990c68a1c60e4fc9d815105c3d4891fd443097d
---

# 思维链推理忠实度的干预评估报告

报告研究模型生成的思维链是否忠实反映其作答过程：主要使用经人类反馈强化学习微调的1750亿参数模型，在八项选择题任务中为每题采样100条推理，通过逐步截断、插入错误、替换为无信息填充符及改写措辞，分别检验事后解释、额外计算和措辞隐含编码等假设，并以答案变化及准确率衡量影响。结果显示，模型对思维链的依赖随任务明显变化，截断与插错评估均显示AQuA和LogiQA的事后推理较少，但这种依赖与准确率收益关联不强；七项任务使用思维链后准确率提高，其中AQuA提高15.32个百分点，HellaSwag反而下降4.69个百分点，而填充符未带来提升、改写措辞通常保留原有准确率。规模实验中，130亿参数模型在八项任务中的七项比1750亿参数模型更常因思维链改变答案，合成加法实验也显示更大模型及更简单任务具有更多事后推理迹象；不过，这些干预只能提供特定忠实度假设的证据，无法直接确认文本推理与模型内部过程一致。

**阅读价值：**可为推理解释的评估设计提供参考：结合截断、插错、措辞改写和填充符对照，分别检查答案是否依赖推理内容及性能提升的可能来源；比较模型时同时报告准确率与忠实度指标，避免把答题收益直接视为解释可靠性的证据。

**证据与限制：**报告缺少独立观察模型真实内部推理的手段，各项测试不能单独证明忠实度，也未穷尽所有失真机制。实验主要针对经RLHF微调的模型、八项选择题及合成加法任务，不能直接推广到其他训练方式或所有任务；更小模型也不必然更忠实，能力不足时可能无法有效使用思维链。

[原文](https://assets.claude.com/827afa7dd36e4afbb1a49c735bfbb2c69749756e.pdf)
