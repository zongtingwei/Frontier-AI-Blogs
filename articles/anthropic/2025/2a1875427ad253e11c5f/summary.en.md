---
article_id: 2a1875427ad253e11c5f
source_content_hash: 481f13c17291e95da0b9a30a5a49e3fd7b0e22a625fdc61813788f614d8580f0
source_summary_hash: 79e7d8bff21fdff034e829777c63972b4e7bb77fdd81a0720c9cd0227a1df2ad
generated_at: '2026-11-24T06:26:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: C APABILITY R EMOVAL IN LLM S
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:12+00:00'
  input_hash: 53324d201c7349c6bdac46e71084dd438bd4e8b67674d4d0450a0a02df0c0d37
---

# SGTM: Localizing Target Knowledge to Designated Parameters via Gradient Masking to Remove LLM Capabilities

The report proposes Selective GradienT Masking (SGTM), an improved Gradient Routing pre-training knowledge-localization method: a small set of attention heads and MLP hidden units in each transformer block are designated as forget parameters; gradients on retain samples are masked so target-domain data only updates these parameters, forget parameters are zeroed in forward passes on retain samples, and are cleared after training to remove the target knowledge. In bilingual TinyStories experiments (64M model, removing Spanish), the report quantifies leakage of unlabeled forget data into non-forget parameters: leakage declines with scale from 8M to 64M parameters, with the 64M model showing leakage below 0.02 at up to 40% undetected rate, and gradient-norm analysis supports a self-reinforcing localization mechanism. In English Wikipedia experiments (254M model, 3.7B tokens, removing biology knowledge), SGTM achieves higher forget loss than both weak and strict filtering at any fixed retain loss, with about 5-6% compute-efficiency loss on general knowledge; under adversarial fine-tuning SGTM needs 350 steps (92M forget tokens) to recover baseline loss, comparable to strict filtering, while RMU needs only 50 steps (13M tokens). The report positions the method as one layer in defense-in-depth rather than a standalone solution.

## Practical use

Provides researchers dealing with noisy training-data labels a pre-training capability-removal reference more robust than data filtering: useful for comparing retain/forget trade-offs under imperfect labeling, designing knowledge-localization mechanisms, and understanding relearning-speed differences among SGTM, RMU, and data filtering under adversarial fine-tuning. Code is open-sourced on GitHub.

## Evidence and limitations

Experiments use only 64M and 254M parameter models, far smaller than frontier systems, so results are proof-of-concept rather than evidence of large-scale scalability; the forget set (~4% of training tokens) may be larger than in real scenarios. Evaluation uses proxy tasks (removing Spanish or Wikipedia biology) and loss metrics rather than direct dangerous-capability benchmarks like WMDP or CBRN risks; SGTM's vulnerability to context attacks is expected to resemble data filtering, and it incurs a 5-6% compute-efficiency loss on general knowledge.

[Source](https://arxiv.org/pdf/2512.05648)
