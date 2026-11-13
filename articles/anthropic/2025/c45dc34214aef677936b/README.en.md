# Modifying LLM Beliefs with Synthetic Document Finetuning

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-24

The research introduces synthetic document finetuning (SDF): documents around a chosen proposition are generated, then used to finetune the model to act as if it believes the proposition across contexts, evaluated with behavioral tests and internal representation probes. Experiments implanted various false beliefs, though the least plausible propositions were harder to install stably; the authors also present simplified proofs of concept, including overwriting answers with false dangerous knowledge and inducing malicious behavior that leaves detectable traces.

## Practical use

Provides a method and open reproduction entry point for studying knowledge modification, forgetting, and misalignment detection, and shows how testing across contexts can distinguish surface compliance from more stable behavioral change.

## Evidence and limitations

Beliefs are defined behaviorally, not as confirmed subjective belief; the technique is not a deployment method, and inference or external information may restore true knowledge. The appendix reports some degraded safety metrics, and later corrections also reduced the claimed benefit of the document revision step to something more modest.

[Source](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf)
