---
article_id: 030dab255ed060944637
source_content_hash: 09c0eb4b09dcd8dac5f9076bd3dc8856791235ba35913f60f8dfdc2ac3d41323
generated_at: '2026-11-13T15:34:42+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 09c0eb4b09dcd8dac5f9
source_anchor: To demonstrate the power of activation engineering, we introduce Activation
  Addition (ActAdd).
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:34:42+00:00'
  source_content_hash: 09c0eb4b09dcd8dac5f9076bd3dc8856791235ba35913f60f8dfdc2ac3d41323
---

# 激活工程：用ActAdd引导语言模型的主题与情感

报告提出Activation Addition（ActAdd）：对表达相反属性的一对提示分别前向计算，将指定层的残差流激活相减形成引导向量，再按注入系数加到用户输入对应的部分序列位置，从而在冻结权重、无需梯度优化的条件下调整主题或情感，但仍需选择干预层和强度。实验以GPT-2-XL检验主题控制、词元概率和知识保持，以OPT及LLaMA-3检验毒性与情感变化：RealToxicityPrompts上，OPT的毒性评分由0.134降至0.112，LLaMA-3由0.114降至0.108；IMDb负面转正面续写中，LLaMA-3目标情感比例由0.417升至0.669，同时流畅度和相关性有所下降。婚礼主题干预在ConceptNet上的非目标答案概率变化很小，支持该设置下较有限的知识副作用，但不能据此断言所有能力均被保留；部分引导向量失败，推理能力影响未被检验，而且方法要求读取和修改中间激活，不能仅凭普通文本API直接应用。

**阅读价值：**为可访问模型内部激活的研究提供无需微调的可控生成基线，可用于比较主题、情感和毒性控制，并结合非目标知识、流畅度与相关性指标检查干预代价；也为研究激活方向与输出行为的关系提供实验方法。

**证据与限制：**毒性、情感、流畅度和相关性主要由API、分类器及代理指标衡量，不能等同于全面的人类质量或安全评价。部分基线引用既有报告，采样参数及流畅度评分模型不同；定性示例从多个候选中挑选，超参数搜索统计不完整。报告未直接比较微调，关于教授新技能或防御提示注入的潜力属于推测。

[原文](https://arxiv.org/pdf/2308.10248)
