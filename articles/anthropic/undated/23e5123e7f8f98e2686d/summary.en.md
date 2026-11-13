---
article_id: 23e5123e7f8f98e2686d
source_content_hash: ac19ae01851c5c281a65f204a5a62b1d158f537913e0077a7dd4bbe0a0a42ff7
source_summary_hash: e01b40bd477c9c6c40a596def111a3857c13ecfc4d91fc5b96217371e584d2b2
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The basic argument is that knocking out induction heads decreases the
  amount of in-context learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: d1769c9dca597b131a93d67df974705781f119678a167b5f0e8ec81a160c5af2
---

# In-context Learning and Induction Heads

The article investigates whether induction heads—attention heads that improve prediction by matching earlier patterns and copying what followed them—are the main mechanism behind Transformer in-context learning. Analyzing 34 models, the authors combine early-training capability phase changes, architectural interventions, ablations on small models, and abstract pattern-matching examples to present six complementary lines of evidence. Causal and mechanistic evidence is strong for small attention-only models, while the claim that induction heads explain most in-context learning in larger models remains a preliminary hypothesis.

## Practical use

Provides methods for studying in-context learning, including per-position loss, attention-head behavior detection, and ablation analysis, plus a concrete case linking internal circuits to training dynamics.

## Evidence and limitations

The main metric measures the difference in prediction loss before and after context, not directly equivalent to overall few-shot task capability; full-scale models were not ablated, correlations may be confounded by other mechanisms forming at the same time, and safety implications remain research-level insights.

[Source](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)
