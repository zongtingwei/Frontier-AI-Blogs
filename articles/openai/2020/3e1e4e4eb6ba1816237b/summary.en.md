---
article_id: 3e1e4e4eb6ba1816237b
source_content_hash: 942c69ab979ec2936017a8871dd613e98384a318f5ea30cb185f097eab027d4c
source_summary_hash: f357fa3a601af8635b3a25fe65a4c0bd44401b3083406ab1f670ff775e2b7c1a
generated_at: '2026-12-18T01:59:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the amount of compute needed to train a neural net to the same performance
  on ImageNet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:42+00:00'
  input_hash: 7179431a1790d3abf0d8e31ffbc7a2f454a17587874684c76aad63e0e49257b7
---

# AI and Efficiency: An Analysis of Algorithmic Efficiency Trends

An OpenAI analysis finds that since 2012, the compute needed to reach the same ImageNet classification performance has halved every 16 months; reaching AlexNet-level performance now takes 44x less compute than in 2012, versus only 11x from Moore's law alone. The analysis draws mainly on open-source reproduction implementations, observing a 17-month halving period at the ResNet-50 level, while faster efficiency gains occur on tasks like translation, Go, and Dota 2 over shorter timescales—for example, Transformers used 61x less compute than seq2seq to match WMT'14 English-French translation performance. OpenAI states that algorithmic and hardware efficiency gains multiply, and announces it will begin publicly tracking efficiency SOTA on ImageNet and WMT14.

## Practical use

Provides a quantitative basis for estimating how much of progress in heavily resourced AI tasks comes from algorithms versus hardware, useful for training-cost forecasting, research resource planning, and compute-measurement discussions in AI policy.

## Evidence and limitations

The data points come from only a few tasks, so generalization to other AI tasks is unclear; the analysis covers only final training-run costs of optimized models rather than total development cost, and does not quantify algorithmic breakthroughs needed for first-time capabilities. The authors explicitly decline to speculate on whether the trend can be extrapolated, and the estimates are official analyses rather than experimentally validated results.

[Source](https://openai.com/index/ai-and-efficiency)
