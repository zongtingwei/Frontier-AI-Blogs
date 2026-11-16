---
article_id: fdd70d11dc4f880341b4
source_content_hash: 574eb7842ba6e77d4db1948a588bb679273b5f819ebf8c3130afda5893b18cf1
generated_at: '2026-11-16T15:42:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 574eb7842ba6e77d4db1
source_anchor: "Our model achieved 80.0% on\n                                    \
  \    IMO-AnswerBench and 65.7% on the advanced IMO-Proof Bench"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:42+00:00'
  source_content_hash: 574eb7842ba6e77d4db1948a588bb679273b5f819ebf8c3130afda5893b18cf1
  reading_scope: full_text
---

# IMO-Bench技术报告：面向IMO级别的数学推理评测基准套件

报告介绍IMO-Bench，一套经IMO奖牌得主和数学家审核的奥数级评测基准，包含三个部分：IMO-AnswerBench（400道经专家改造（robustification）以避免记忆化的短答案题，覆盖代数、组合、几何、数论各100题）；IMO-Proof Bench（60道证明题，分basic与advanced各30题，advanced含18道新题、6道改造版IMO 2024题和6道USAMO 2025题）；IMO-GradingBench（1000个带人类专家0-7分评分的证明评分样本）。评测使用基于Gemini 2.5 Pro的AnswerAutoGrader和ProofAutoGrader自动评分。结果显示Gemini Deep Think（IMO Gold）在IMO-AnswerBench达80.0%，领先最佳非Gemini模型Grok 4约6.9%；在advanced IMO-Proof Bench达65.7%，而所有非Gemini模型低于25%（最佳为Grok 4 (heavy)的23.3%）。AnswerAutoGrader与人类评分一致率约98.9%（正确类），ProofAutoGrader与人类评分的Pearson相关系数为0.93-0.96。报告还指出模型常见错误包括无依据假设、猜答案等，以及自动评分器会漏判高级逻辑错误或对非常规正确解过严。

**阅读价值：**可用于了解IMO级数学推理评测的设计方法，包括题目改造（防止记忆化）、证明评分细则（0-7分制映射到Correct/Almost/Partial/Incorrect四级）、自动评分器的提示词设计；报告公开了基准题目构成、各主流模型的具体得分表和自动评分的可靠性验证方法，适合需要构建或复现数学推理评测、研究自动证明评分局限性的读者参考。

**证据与限制：**报告由Google DeepMind发布，基准用于其自身IMO 2025金牌模型的开发，存在利益相关；模型得分依赖特定查询日期（2025年7-9月），不代表模型当前能力。ProofAutoGrader并非人类专家的完美替代，会高估分数、漏判看似合理的逻辑错误、对未预期的正确解法过严；报告主要结果以人类专家评分为准。报告自述两大局限：人工评测成本高，以及基准公开后可能被爬取进入训练数据导致污染和基准失效。模型对比中的差距（如6.9%、42.4%）为报告自报数据，未经第三方复核。

[原文](https://arxiv.org/pdf/2511.01846)
