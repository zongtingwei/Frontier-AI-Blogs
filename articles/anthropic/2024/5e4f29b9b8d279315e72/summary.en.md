---
article_id: 5e4f29b9b8d279315e72
source_content_hash: 0cbdb6b491cc54b1930166e5aaeb7295f8cce1e0327be93c504e41cc10471d12
source_summary_hash: 458ef04b533fa08b40e46e7766dfe266377d124d2262ad1367f471be6febee56
generated_at: '2026-11-13T10:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Ignoring question clustering may lead researchers to inadvertently
  detect a difference in model capabilities
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: e002ffd5ee761f1143a852e6611e923bc70de869ccc71416f233921c224f5f78
---

# A Statistical Approach to Model Evaluations

The article asks whether score differences reflect real capability or question sampling and response randomness, and offers five statistical recommendations: report standard errors, cluster correlated questions, reduce within-question variance, analyze paired differences, and run power analyses. For chain-of-thought evals, it suggests repeated sampling with per-question means computed first; model comparisons should use paired analysis over shared questions. Ignoring question clustering can materially underestimate uncertainty and lead to mistaken judgments of model differences.

## Practical use

Guides adding confidence intervals to eval reports, using question-level paired comparisons, and sizing question counts and repeated-sampling budgets against target effect sizes.

## Evidence and limitations

Statistical inference depends on sampling distributions, correlation structure, and related assumptions; precise estimates on identically distributed questions do not capture full real-world capability, and statistics cannot resolve all evaluation validity problems.

[Source](https://www.anthropic.com/research/statistical-approach-to-model-evals)
