---
article_id: 375636ca376ce3b4f4ff
source_content_hash: ddab7cd70e897ceb79b2898c46722f201ec1dd57875b65b5cd60b49c457c195e
source_summary_hash: 32d321b566f3043eac4d2c16b781d6b12a6e1933eff3f6551731be033f9be640
generated_at: '2026-11-16T11:07:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: developers must evaluate for dangerous capabilities and alignment (see
  below)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:04+00:00'
  input_hash: 6d6bd29cd5fe944ac69746c0837f3f003d803df17e310c5b042429b2b434534f
---

# An Early Warning System for Novel AI Risks

This DeepMind blog introduces a framework for evaluating general-purpose AI models against extreme risks such as dangerous capabilities in manipulation, deception, and cyber-offense, co-authored with colleagues from Cambridge, Oxford, Toronto, Montréal, OpenAI, Anthropic, and other institutions. The framework recommends developers evaluate both 'dangerous capabilities' and 'alignment', and proposes a rule of thumb: a model with a capability profile sufficient to cause extreme harm should be treated as highly dangerous, requiring an unusually high standard of safety to deploy. The blog also outlines a blueprint for embedding evaluations into training and deployment decisions, covering responsible training, responsible deployment, transparency, and appropriate security.

## Practical use

Provides structured thinking and a decision-process blueprint for extreme-risk evaluation, useful for AI developers and policy researchers designing model evaluation and governance processes.

## Evidence and limitations

This is a research framework proposal of reference value, not a mature evaluation system that catches all risks; the blog explicitly states model evaluation is not a panacea, as some risks depend on external social, political, and economic factors, and must be combined with other risk assessment tools.

[Source](https://deepmind.google/blog/an-early-warning-system-for-novel-ai-risks)
