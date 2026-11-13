# In-context Learning and Induction Heads

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article investigates whether induction heads—attention heads that improve prediction by matching earlier patterns and copying what followed them—are the main mechanism behind Transformer in-context learning. Analyzing 34 models, the authors combine early-training capability phase changes, architectural interventions, ablations on small models, and abstract pattern-matching examples to present six complementary lines of evidence. Causal and mechanistic evidence is strong for small attention-only models, while the claim that induction heads explain most in-context learning in larger models remains a preliminary hypothesis.

## Practical use

Provides methods for studying in-context learning, including per-position loss, attention-head behavior detection, and ablation analysis, plus a concrete case linking internal circuits to training dynamics.

## Evidence and limitations

The main metric measures the difference in prediction loss before and after context, not directly equivalent to overall few-shot task capability; full-scale models were not ablated, correlations may be confounded by other mechanisms forming at the same time, and safety implications remain research-level insights.

[Source](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)
