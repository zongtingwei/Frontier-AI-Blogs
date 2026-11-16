---
article_id: 4e99df8b1acdb0469172
source_content_hash: 64849881a838a3a329c7aeca8c687f0682f7da01a100374564b3ccd0a884e620
generated_at: '2026-11-16T15:44:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 64849881a838a3a329c7
source_anchor: Med-PaLM 2 scored up to 86.5% on the MedQA dataset, improving upon
  Med-PaLM by over 19%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:29+00:00'
  source_content_hash: 64849881a838a3a329c7aeca8c687f0682f7da01a100374564b3ccd0a884e620
  reading_scope: full_text
---

# Med-PaLM 2 技术报告：迈向专家级医学问答的大型语言模型

本报告介绍 Google Research 与 DeepMind 开发的 Med-PaLM 2，该模型基于 PaLM 2，在 MultiMedQA 训练集（MedQA、MedMCQA、HealthSearchQA、LiveQA、MedicationQA）上做指令微调，并提出新的 ensemble refinement（ER）提示策略：先让模型对同一问题生成多条推理路径，再以其为条件生成精炼答案并做多轮多数投票。在 MedQA（USMLE 风格）上，统一模型用 ER 达 85.4%，仅用 MedQA 微调的版本最高达 86.5%，比 Med-PaLM（67.2%）提升超过 19 个百分点，并报告了 MedMCQA 72.3%、PubMedQA 81.8%（自一致性）及多项 MMLU 临床主题接近或超过当时最优的成绩，与 GPT-4、GPT-4-base 做了对比。长 form 评估方面，在 1066 条消费医疗问题的成对排序中，医师评判 Med-PaLM 2 答案在九个临床相关维度中的八个优于医师本人答案（p < 0.001），如更符合医学共识（72.9% 对 11.8%）；在两个新引入的对抗性问题集（一般 58 题、健康公平 182 题）上，其各维度均显著优于 Med-PaLM，例如低伤害可能性为 90.6% 对 79.4%。报告还做了训练语料与测试题重叠分析（0.9%–48.0%），发现重叠题目上成绩略高但差异多不显著。

**阅读价值：**可用于了解医学 LLM 的领域微调与提示策略（尤其是 ensemble refinement 的两阶段设计与采样成本）、MultiMedQA 与对抗性长文本评估框架、以及测试集污染的保守重叠分析方法；其多维医师评分 rubric 与成对排序流程可为医学模型评估设计提供参考。

**证据与限制：**报告自述评测 rubric 未经正式验证，医师答题未限定具体临床场景且每人每题仅一答，结果不能推广到所有医学问答场景；Med-PaLM 2 答案更长可能影响偏好评分；对抗性评测范围有限，不能视为安全、偏见与公平性的全面评估；模型输出的伤害可能性与共识符合度均属人工评测结果，报告明确指出尚需在真实世界环境中进一步验证有效性与安全性。

[原文](https://arxiv.org/pdf/2305.09617)
