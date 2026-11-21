---
article_id: 4d349c1fc276c5288cbb
source_content_hash: 10471dcf560b2448582fac2e306a4f4e3555406f601fa10ce8a57eae6346ccf1
generated_at: '2026-11-21T03:36:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 10471dcf560b2448582f
source_anchor: a retrospective multimodal benchmark comprising 99 medicinal chemistry
  problems based on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:36:41+00:00'
  source_content_hash: 10471dcf560b2448582fac2e306a4f4e3555406f601fa10ce8a57eae6346ccf1
  reading_scope: full_text
---

# MedChemBench：评估药物化学中多模态推理能力的基准报告

该技术报告介绍 MedChemBench（MCB），一个基于近期论文与专利构建的回顾性多模态基准，包含99道药物化学任务，来源117篇文献，涉及761个独立评分分子结构。任务分七类：整合性先导化合物选择（48题）、SAR预测（26题）、ADME与递送（8题）、安全性与风险（4题）、分子设计与枚举（6题）、实验生物学与机制（3题）、逆合成（4题）；85/99任务跨越多个科学领域。评分结合确定性检查（如 RDKit 规范化 SMILES 精确匹配）与 GPT-6 Astra 判分的科学推理 rubric，四个评分组件的平均占比分别为分子结构37.49%、科学论证35.78%、排序与候选选择17.51%、数值/分类预测8.92%。报告评测十一个 GPT 模型共61种模型-推理强度组合、60,390条回复：最高平均分83.83%（GPT-6 Astra max effort）；在所有模型共享的 xhigh 设置下，分数介于35.02%（GPT-6 Luna）至83.33%（GPT-6 Astra）。模型差异最大的是分子结构重建：xhigh 下 GPT-6 Astra 得95.37%，而 GPT-5.6 Sol 仅47.31%，部分模型出现严重连接性与立体化学错误。加入来源 DOI 后平均分变化仅-0.23至+0.80个百分点，但无法排除训练数据记忆。

**阅读价值：**可用于了解前沿大模型在真实药物化学决策任务（先导选择、SAR预测、ADME预测、逆合成等）上的实际能力边界与失分模式；其评分体系（分子图精确匹配、按倍数误差给分的数值预测、Jaccard 集合评分与模型判分 rubric）可作为构建同类科学基准的方法参考；报告还给出测试时计算量提升与分数的关系及污染检验方法。

**证据与限制：**基准为回顾性单轮评估，数值预测主要衡量与单一历史案例的一致性，不代表前瞻性实验成功；来源发表年份中位数为2025，记忆污染风险未被 DOI 测试完全排除；开放性设计与合成题部分绑定参考答案，可能低估可行的替代方案；GPT-6 Astra 已得83.83%，基准接近饱和；临床开发不在范围之内，结果仅为模型评测，不构成对真实药物研发效果的验证。

[原文](https://cdn.openai.com/pdf/09c4ec60-a32e-4652-837b-1811368a3bb0/medchembench-paper.pdf)
