---
article_id: b121cb5ff5d2cdc6d9dd
source_content_hash: e79005a6571617271314c20f8db613f1689fe3540d724b77008d35105e8e8ca0
generated_at: '2026-11-13T15:09:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e79005a6571617271314
source_anchor: we estimate the accuracy of experienced AI safety researchers on our
  dataset at 77%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:42+00:00'
  source_content_hash: e79005a6571617271314c20f8db613f1689fe3540d724b77008d35105e8e8ca0
---

# TASTE：评测AI模型判断AI安全研究提案能力的技术报告

报告介绍TASTE（The AI Safety Taste Evaluation），报告称这是首个衡量模型评估AI安全研究提案能力的基准。构建流程分三步：用基于Claude Opus 4.6的脚手架从93份Anthropic Fellows Program人工提案出发生成45个动机问题提示和135份模型提案；招募10名来自MATS和Constellation、经验6个月至4年的AI安全研究者，先独立评分（1–5分的三轴评分与偏好排序），再两两讨论后修订，并报告每题置信度；最后过滤出92对提案偏好（覆盖50份提案），过滤条件为强置信度、讨论后评分差至少2分及提案出现次数上限10。以留存研究者隐含偏好估计的专家一致性为77%，多数前沿模型仅约41%–60%，最高为Fable 5的60%（最大推理算力下），其余多在随机水平附近。讨论加置信度过滤使标签与留存研究者一致率从53%升至68%。Fable 5是唯一在两种评测设置下都随测试时算力明显提升的模型（低算力48%至最高60%）；失败原因包括位置偏置及过度关注提示词（隐藏提示词使within-prompt对平均提升17个百分点）。

**阅读价值：**可作为衡量模型在难以验证的AI安全研究任务上判断力的留出评测；其数据收集经验——置信度标注、成对讨论、按分数差和领域专长过滤——可复用于其他模糊任务的专家偏好采集；对分歧来源的分析（如23%源于经验先验不同）帮助设计更高信号的人工标注流程。

**证据与限制：**基准仅92对、50份提案，数据点少且不独立，消融分析信息有限；人类标注者仅10人，偏好未必代表更广泛的研究者群体；专家一致性77%是基于留存分数比较的估计，报告认为该估计可能偏低；报告中模型成绩为报告时的评测结果，属主观偏好代理，不代表对提案实际研究价值的客观验证。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/dd5feddcb3b7d20aadda6af4093ac1fb0c9d419e.pdf)
