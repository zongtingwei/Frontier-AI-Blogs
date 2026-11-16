---
article_id: a0db77b024e6281c55a1
source_content_hash: 6aff0b43a02ab855fb72bfaebdbfa4fca5f342bd8f76bfab8bc5e47b2c111469
source_summary_hash: 8aacf5fbcec4ba752494d7fb11e4041f5ac69f243c0f04ff2910fd30aec74dad
generated_at: '2026-11-16T06:36:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we ran a series of quantitative experiments, where we modified certain
  features and tracked
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:55+00:00'
  input_hash: 23a118a7a6a5ff8340094778c643b3f2fe2fc910b03890f857a3f903355605c6
---

# Evaluating feature steering: A case study in mitigating social biases

Anthropic ran quantitative feature-steering experiments on Claude 3 Sonnet targeting 29 social-bias-related features, evaluated with BBQ, model-written evals, MMLU, and PubMedQA. Steering factors within a "sweet spot" of (-5,5) did not significantly impair model capability, but off-target effects were observed (e.g., a "gender bias awareness" feature also affected age bias), and "neutrality" and "diverse perspectives" features reduced bias scores across nine social dimensions with little capability loss.

## Practical use

Helps readers understand the quantitative effects, scope, and risks of feature steering as a model behavior intervention, offering empirical reference for interpretability research and safety evaluation design; lessons and future directions (SAE scale, circuit research, multiplicative/conditional steering) are useful for follow-up experiment design.

## Evidence and limitations

Findings rest on a 34M-parameter SAE, static multiple-choice evaluations, and noise estimates from 10 samples per question, with only 29 of millions of features tested; feature labels were auto-generated and may be inaccurate, and the comparison with prompt engineering was preliminary—results should not be extrapolated directly to other models or deployment settings.

[Source](https://www.anthropic.com/research/evaluating-feature-steering)
