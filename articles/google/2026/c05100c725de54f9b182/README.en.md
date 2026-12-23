# How we got Gemini back to the frontier

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-22

A Google DeepMind Q&A with Gemini post-training lead Melvin Johnson covers how the team rebuilt coding and agentic data, post-training approaches, and evaluation pipelines from scratch, using fast iteration on small models (Flash 3.5 to 3.8) to inform the new base model. Model behavior is treated as an engineering problem: Neon reduced underserved requests by 43% and overreach by 13% versus Carbon, and Helium matches Hydrogen's top intelligence score at the default thinking setting with over 40% fewer output tokens, with internal coding tests estimating 20–30% lower cost and 40% fewer reverted edits. Over 100,000 Google engineers use agent-first workflows providing daily blind-test feedback.

## Practical use

Offers concrete Google practices for post-training iteration, agentic behavior metrics (underserving, overreach, honesty), and layered safety guardrails (sandbox permission boundaries, monitoring rules for chain-of-thought that neither penalize nor optimize), useful as a practical reference for building reliable agents.

## Evidence and limitations

All figures (e.g., 43%, 40%, 0.09% misaligned action rate, 99.2% honesty pass rate) are Google self-reported or internal evaluation results, not independently verified; efficiency and cost figures are estimates. Process descriptions are company accounts, and RSI-related work notes full researcher supervision rather than autonomous agent development.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson)
