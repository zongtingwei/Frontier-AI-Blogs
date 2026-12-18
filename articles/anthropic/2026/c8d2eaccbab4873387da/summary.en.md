---
article_id: c8d2eaccbab4873387da
source_content_hash: f53d69accc55df5df7ba1ff71055bcfd26f0a5ebb28e270de5f3782e44be27f8
source_summary_hash: 773a0cf449fbb6377be69e1b68a0ea8767e1583820d5605d1ef71dba9d7d4443
generated_at: '2026-12-18T01:58:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: build evals from real work, run every effort setting, score speed,
  cost, and consistency
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:58+00:00'
  input_hash: 4087cfdd3c41627001555be9a59df5ea912f0d715112b58cda1c3c55b31dc39e
---

# How to evaluate new models: four best practices from six teams

The post compiles evaluation practices from Optiver, Rogo, Deloitte, Walleye Capital, Factory, and Box: build evals from real work tasks, retest all effort settings when new models launch, score cost, latency, and consistency alongside pass rates, and keep updating the evals themselves. It cites concrete numbers, such as Optiver finding Opus 5.5 at medium effort matched Opus 5 at extra-high (75.7% vs 75.0%) while using 53% fewer output tokens, and Deloitte's code review evals showing Opus 5.5 at low effort catching 72% of known bugs versus 56% for Opus 5 at high effort.

## Practical use

Offers an actionable checklist for teams designing their own model evaluations: start from real work inputs and standards, sweep effort settings and reset defaults with new models, log latency, cost, and variance, and retire saturated tasks and add difficulty. The reported numbers can be used to compare quality-versus-token-cost tradeoffs across effort levels.

## Evidence and limitations

All figures are self-reported internal results from specific companies, limited to their workloads (finance, code review, business analysis, content management) and not necessarily generalizable. The numbers reflect model performance at publication time and are not predictions for future models; the post is an Anthropic resource and comparisons cover only its own models.

[Source](https://claude.com/resources/articles/how-teams-evaluate-new-models)
