# Verbalizable Representations Form a Global Workspace in Language Models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article introduces the Jacobian lens (J-lens), which reads verbally reportable concepts from model internals via cross-context-averaged Jacobian matrices, with their sparse combinations characterized as J-space. Experiments involving replacement, injection, and ablation in Claude models found these representations support verbal report, instruction modulation, internal reasoning, and flexible generalization; suppressing them harms some complex reasoning, while much routine text processing continues. The study also presents audit cases identifying unstated strategies and reports that counterfactual reflection training improved behavior on two honesty benchmarks, with gains partially or largely reversed by ablating the relevant representations.

## Practical use

Gives researchers a method to read unexpressed intermediate concepts, localize reasoning steps, and test their causal roles; after precomputation each layer can be read out via matrix multiplication, making it a supplementary safety-auditing tool. The counterfactual reflection training results offer an experimental reference for influencing model behavior through auxiliary reflection text.

## Evidence and limitations

Evidence comes mainly from the studied Claude models and limited tasks, and cannot establish subjective experience or full replication of the human brain's workspace. J-lens is largely constrained by single-token vocabularies, struggles to express relations between concepts, and some readouts are uninterpretable; automated misaligned behavior could bypass J-space. Reflection training gains come from model-scored benchmarks, and broad generalization remains undetermined.

[Source](https://transformer-circuits.pub/2026/workspace/index.html)
