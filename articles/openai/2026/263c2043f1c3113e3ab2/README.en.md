# Inside our approach to the Model Spec

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

The article explains the structure and purpose of OpenAI's Model Spec as a public framework for model behavior: instruction hierarchy resolves conflicts, with non-overridable safety rules and adjustable defaults balancing safety, user freedom, and developer control. It serves training, evaluation, internal collaboration, and public oversight, using concrete examples and judgment criteria for ambiguous situations. It also describes supporting situational evaluations and a feedback-based revision mechanism, emphasizing that the Spec describes intended behavior and actual models have not fully reached it.

## Practical use

Helps developers distinguish hard boundaries from overridable defaults, and gives researchers a framework for designing behavioral evaluations, analyzing anomalous outputs, and providing policy feedback.

## Evidence and limitations

This is a statement of behavioral goals and governance process, not a complete training implementation or product-wide safety specification; training lag, coverage gaps, and generalization errors can cause divergence between actual behavior and the spec.

[Source](https://openai.com/index/our-approach-to-the-model-spec)
