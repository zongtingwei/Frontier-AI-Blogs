---
article_id: 8b4a0f42603562f1f3fe
source_content_hash: acd4c24b27cb18e5a56ea9aa11f39ea060b7863929b36efb7a5c77d4d562c3f8
source_summary_hash: 473df492aa39d7d92a8120d112291d70f8c104ac3459fe8ce5c4fb222ff52d26
generated_at: '2026-12-13T12:42:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the relationship between the number of queries tested and the highest
  (log) risk probabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:23+00:00'
  input_hash: c419bf19db415f8a41272fd4f51ded84902a0108f28e2dd489506c2deb7c18b5
---

# Forecasting Rare Language Model Behaviors with Power-Law Extrapolation

Anthropic's Alignment Science team proposes predicting rare dangerous model behaviors via power-law relationships: they measure the probability of harmful responses under different prompts and find a power law between the number of queries and the highest log risk probability, allowing extrapolation from few queries (e.g., 900) to worst-case risk at hundreds of thousands of queries. In validation, when extrapolating from 900 to 90,000 queries, 86% of predictions fell within one order of magnitude of true risk; for selecting the worst-case query risk, mean absolute error was 0.05, 2.5x better than the baseline's 0.12. Applied to compute allocation in automated red-teaming, it chose the optimal model in 79% of cases.

## Practical use

Offers a method for pre-deployment safety evaluation: when dangerous behavior is too rare to catch in standard evaluations, power laws can estimate risk at larger scales from small tests and guide compute-allocation decisions between model scale and query counts in red-teaming.

## Evidence and limitations

Results are based on experimental settings in the paper (harmful information provision, multiple-choice-style misbehavior tests, automated red-team simulations), and prediction accuracy is limited (some errors exceed an order of magnitude). Both the blog and paper note the method is immature and cannot replace direct verification of rare risks.

[Source](https://www.anthropic.com/research/forecasting-rare-behaviors)
