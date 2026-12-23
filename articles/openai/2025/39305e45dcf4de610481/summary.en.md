---
article_id: 39305e45dcf4de610481
source_content_hash: 3b2db1ad1777a84ff5fc3b77cddec3eec3c3556021ace8c768143ff435094ac6
source_summary_hash: 65633cc70cbca4837e81ad14dc007562b29e02d90d5e1f48712bc47c0689260a
generated_at: '2026-12-23T01:40:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: language models hallucinate because standard training and evaluation
  procedures reward guessing over acknowledging uncertainty
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:46+00:00'
  input_hash: 1a4924cfc955eee2d6f26d033bb86d45a520a443dd6960fc9521442432bb8719
---

# Why language models hallucinate

An OpenAI research paper argues that language models hallucinate because standard training and evaluation procedures reward guessing over acknowledging uncertainty. Benchmarks scored only on accuracy encourage guessing: in SimpleQA, OpenAI o4-mini scored 24% accuracy with a 75% error rate, while gpt-5-thinking-mini scored 22% accuracy with a 52% abstention rate and only a 26% error rate. The paper also traces hallucinations to next-token pretraining: regular patterns like spelling fade with scale, but arbitrary low-frequency facts such as pet birthdays cannot be predicted from patterns.

## Practical use

Helps readers understand the statistical mechanisms and evaluation-incentive problems behind hallucinations, and can inform benchmark scoring that penalizes confident errors and gives partial credit for appropriate expressions of uncertainty. It also clarifies common misconceptions, such as the ideas that hallucinations are inevitable or that raising accuracy alone would eliminate them.

## Evidence and limitations

The main claims come from OpenAI's research paper and official analysis, offering mechanistic explanation and evaluation-design suggestions whose effects depend on whether mainstream benchmark scoring is actually reformed. The SimpleQA figures are officially reported model comparisons and do not represent performance across all benchmarks or real-world usage.

[Source](https://openai.com/index/why-language-models-hallucinate)
