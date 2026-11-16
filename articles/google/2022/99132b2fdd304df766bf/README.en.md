# Standardised Test Suite: A Standardised Evaluation Method for Multimodal Interactive Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-27

The blog introduces DeepMind's Standardised Test Suite (STS) for evaluating agents in temporally extended, multimodal interactions. The method mines behavioural scenarios from real human interaction data; agents watch a replayed scenario, receive an instruction, and complete the interaction offline, with human raters annotating their continuations as success or failure to rank agents by success rate. The authors note that prior proxies (losses, scripted probe tasks) correlate poorly with interactive evaluation, while STS offers control and speed while aligning closely with interactive evaluation.

## Practical use

Useful for understanding how to evaluate human-facing interactive agents in a standardised way, replacing costly and slow real-time interactive evaluation; early experiments suggest annotation automation may be possible, and researchers can reuse the methodology and system design.

## Evidence and limitations

The annotation automation is only an early experimental result and not yet mature; evaluation still requires human raters, and findings are based on the blog's experiments at the time, without specific numerical results.

[Source](https://deepmind.google/blog/evaluating-multimodal-interactive-agents)
