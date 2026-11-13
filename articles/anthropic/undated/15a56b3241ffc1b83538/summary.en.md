---
article_id: 15a56b3241ffc1b83538
source_content_hash: 298d474daef08cb249c97cd5b2ae74f33d419b762de96b00129a411079acca25
source_summary_hash: 9d1bfe3fed569775f3e2c7840a521709e2410c45820edb5fb03025464de9ccd1
generated_at: '2026-11-13T15:54:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We found that language models exhibit similar (or worse) inaccuracies
  and racial biases as COMPAS.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 21273f2714af72b32d83dceb75bd6740ba12c01574f8b5f878ddb3c83c5df912
---

# Predictability, Emergent Capabilities, and Deployment Risks in Large Generative Models

Combining prior research with new experiments, the report distinguishes four features—smooth improvements in aggregate loss with data, compute, and parameter scale, abrupt gains in specific capabilities, open-ended input domains, and open-ended outputs—and argues that predictable aggregate performance does not imply predictable behavior or deployment consequences; cited GPT-3 three-digit addition results rise from below 1% accuracy for models smaller than 6 billion parameters to 8% at 13 billion and 80% at 175 billion. In new zero-shot MovieLens rating experiments, the largest model achieves an RMSE of 0.94, beating a 0.98 baseline but falling short of the then-best level of approximately 0.82; in few-shot COMPAS experiments, a 52-billion-parameter model achieves 63% accuracy versus COMPAS's 66%, with Black-to-white false-positive-rate ratios of 1.5 without race information in the prompt and 2.21 with it. Using 1,000 prompts, 25 generations per prompt, and automated toxicity scoring, the report also observes increasing output toxicity with model scale after controlling for prompt toxicity, and recommends expanded public research compute, ongoing red teaming, and improved evaluation and auditing, while emphasizing that measurement bias in criminal-justice data and automated-scoring limitations prevent these findings from directly measuring real-world harm.

## Practical use

The report helps distinguish scaling-law predictions, task-specific evaluations, and evidence of social risks when designing assessments that cover average performance, group disparities, and open-ended interaction. Its proposals on public compute, red teaming, and governance provide research and policy references, but their implementation effects are not evaluated.

## Evidence and limitations

The experiments concern particular models, datasets, and prompts available at the time and do not establish universal scaling trends; COMPAS data contain measurement bias, limited fairness metrics cannot capture judicial impacts, and the authors explicitly oppose using language models for recidivism prediction. Automated toxicity detectors may also contain group biases, the relationship between their scores and human perceptions remains unclear, historical compute analysis has sampling bias, and extrapolated recommendation performance at larger scales is not an observed result.

[Source](https://arxiv.org/pdf/2202.07785)
