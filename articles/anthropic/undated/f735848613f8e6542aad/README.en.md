# Emergent Introspective Awareness in Large Language Models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The study injects concept vectors into model activations to test whether self-reports have a causal link to internal states, rather than judging introspection from dialogue alone. Experiments found some models can identify injected concepts, distinguish internal representations from input text, and use prior activations to judge whether a prefilled output came from themselves; Claude Opus 4 and 4.1 performed strongest overall, with injection detection success around 20% at appropriate layers and strengths. Models could also modulate some concept representations on instruction, but these capabilities are highly unreliable and context-dependent.

## Practical use

Offers intervention-experiment and control-design references for studying the trustworthiness of model self-reports, and helps distinguish functional introspection from inferred outputs or unverified experience claims.

## Evidence and limitations

Concept injection is an artificial setup, and results are sensitive to prompts, layer positions, and strengths. Metacognitive representations are not directly proven, cross-model differences have confounds, and the research does not show human-like self-awareness or subjective experience.

[Source](https://transformer-circuits.pub/2025/introspection/index.html)
