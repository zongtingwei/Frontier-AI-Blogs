# SGTM: Localizing Target Knowledge to Designated Parameters via Gradient Masking to Remove LLM Capabilities

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/38ae0efe4ea46cf1dfe066ba401ff6b51aaeec1735f58bb78b0cf050b0dbfba4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-05

The report proposes Selective GradienT Masking (SGTM), an improved Gradient Routing pre-training knowledge-localization method: a small set of attention heads and MLP hidden units in each transformer block are designated as forget parameters; gradients on retain samples are masked so target-domain data only updates these parameters, forget parameters are zeroed in forward passes on retain samples, and are cleared after training to remove the target knowledge. In bilingual TinyStories experiments (64M model, removing Spanish), the report quantifies leakage of unlabeled forget data into non-forget parameters: leakage declines with scale from 8M to 64M parameters, with the 64M model showing leakage below 0.02 at up to 40% undetected rate, and gradient-norm analysis supports a self-reinforcing localization mechanism. In English Wikipedia experiments (254M model, 3.7B tokens, removing biology knowledge), SGTM achieves higher forget loss than both weak and strict filtering at any fixed retain loss, with about 5-6% compute-efficiency loss on general knowledge; under adversarial fine-tuning SGTM needs 350 steps (92M forget tokens) to recover baseline loss, comparable to strict filtering, while RMU needs only 50 steps (13M tokens). The report positions the method as one layer in defense-in-depth rather than a standalone solution.

## Practical use

Provides researchers dealing with noisy training-data labels a pre-training capability-removal reference more robust than data filtering: useful for comparing retain/forget trade-offs under imperfect labeling, designing knowledge-localization mechanisms, and understanding relearning-speed differences among SGTM, RMU, and data filtering under adversarial fine-tuning. Code is open-sourced on GitHub.

## Evidence and limitations

Experiments use only 64M and 254M parameter models, far smaller than frontier systems, so results are proof-of-concept rather than evidence of large-scale scalability; the forget set (~4% of training tokens) may be larger than in real scenarios. Evaluation uses proxy tasks (removing Spanish or Wikipedia biology) and loss metrics rather than direct dangerous-capability benchmarks like WMDP or CBRN risks; SGTM's vulnerability to context attacks is expected to resemble data filtering, and it incurs a 5-6% compute-efficiency loss on general knowledge.

[Source](https://arxiv.org/pdf/2512.05648)
