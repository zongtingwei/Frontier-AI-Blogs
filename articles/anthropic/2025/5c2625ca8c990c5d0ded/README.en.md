# Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-08

The paper proposes Selective Gradient Task Masking (SGTM): during training, samples flagged as dangerous update only designated parameters, which are then zeroed to remove targeted knowledge while preserving other capabilities. In experiments on a 254M-parameter model with Wikipedia biology knowledge, SGTM achieved a better retention/forgetting tradeoff than loose or strict data filtering, and regaining baseline biology performance took 7x more fine-tuning steps than RMU. Bilingual experiments found unlabeled target content also tended to update the designated parameters, offering a mechanistic account of robustness to label omissions.

## Practical use

A reference for studying knowledge removal during pretraining, especially for comparing tradeoffs among label noise, retention of adjacent-domain knowledge, compute cost, and difficulty of recovery via retraining.

## Evidence and limitations

Experiments used at most a 254M-parameter model and relied mainly on loss metrics, without directly testing dangerous-capability benchmarks or MoE architectures; the 7x figure comes from a specific fine-tuning setup and does not equal comprehensive safety. Supplying relevant knowledge at inference time can still bypass parameter-level removal.

[Source](https://alignment.anthropic.com/2025/selective-gradient-masking)
