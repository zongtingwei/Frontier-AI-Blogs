# Inside our approach to the Model Spec

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

OpenAI explains the design and structure of its Model Spec, including high-level goals (iterative deployment, preventing serious harm, maintaining its license to operate), the Chain of Command instruction-priority mechanism, non-overridable hard rules versus overridable defaults, and explanation tools such as decision rubrics and positive/negative examples. The Spec is positioned as a public interface describing intended behavior rather than implementation details, with targets set roughly 0–3 months ahead of current behavior. It is openly published and iterated through feedback mechanisms and the Model Spec Evals evaluation suite.

## Practical use

Helps users, developers, and researchers understand how OpenAI defines and prioritizes model instructions, and how to critique and give feedback on model behavior based on a public specification; Model Spec Evals can test whether model behavior matches the Spec.

## Evidence and limitations

The blog states production models do not yet fully comply with the Model Spec: training may lag or introduce inconsistent behavior, long-tail scenarios cannot be fully covered, and generalization may not match expectations. The Spec describes intended rather than achieved behavior, and does not cover aspects beyond the model such as product features or usage policies.

[Source](https://openai.com/index/our-approach-to-the-model-spec)
