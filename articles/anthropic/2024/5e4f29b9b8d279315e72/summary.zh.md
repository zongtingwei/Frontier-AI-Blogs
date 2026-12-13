---
article_id: 5e4f29b9b8d279315e72
source_content_hash: 1f952cb7b84e64c6bf442d7ee89d13f47638e85c3f63ba440e9ef004d02e8ff1
generated_at: '2026-12-13T12:38:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1f952cb7b84e64c6bf44
source_anchor: Drawing on statistical theory and the experiment design literature,
  the paper makes a number of recommendations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:01+00:00'
  source_content_hash: 1f952cb7b84e64c6bf442d7ee89d13f47638e85c3f63ba440e9ef004d02e8ff1
  reading_scope: full_text
---

# 用统计方法评估语言模型评测结果

Anthropic 发布论文《Adding Error Bars to Evals》，针对“两个模型基准分数差异是否真实”的问题提出五项统计建议：用中心极限定理报告均值标准误（SEM）、对相关题目做聚类标准误、通过多次采样或下一词元概率降低题内方差、用配对差异分析替代两样本检验、以及用功效分析确定所需题目数量。博客指出，忽略题目聚类可使标准误低估三倍以上，而前沿模型间题目得分相关性达 0.3 至 0.7，配对分析是一种“免费”的方差缩减手段。

**阅读价值：**为 AI 研究者提供一套可直接套用的评测报告规范：计算置信区间、选择正确的标准误公式、判断评测题目数量是否足以检出预期差异，也可用于评价新评测的设计规模。

**证据与限制：**建议基于统计理论与论文中的示例分析，适用于题目平均计分型评测；博客未给出具体模型评测结果数字，实践中还需结合评测结构（如题目聚类方式）调整方法。

[原文](https://www.anthropic.com/research/statistical-approach-to-model-evals)
