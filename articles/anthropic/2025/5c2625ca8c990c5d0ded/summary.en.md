---
article_id: 5c2625ca8c990c5d0ded
source_content_hash: 43c2eb293f21aa32db55040ce0c9e951eabb57dd7a1f61bab7501d440655ff38
source_summary_hash: eb2ceb6fcdee597bf565a167f8a4f21ddf07ad15011dee6e345604fd435834ac
generated_at: '2026-11-13T10:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: when the model learns from dangerous examples, only the dedicated "removable"
  parameters get updated
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 5d452a34f90bb9d5f70501e5ca334acab1c950f7111fdad456f6b14b4dc79cab
---

# Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs

The paper proposes Selective Gradient Task Masking (SGTM): during training, samples flagged as dangerous update only designated parameters, which are then zeroed to remove targeted knowledge while preserving other capabilities. In experiments on a 254M-parameter model with Wikipedia biology knowledge, SGTM achieved a better retention/forgetting tradeoff than loose or strict data filtering, and regaining baseline biology performance took 7x more fine-tuning steps than RMU. Bilingual experiments found unlabeled target content also tended to update the designated parameters, offering a mechanistic account of robustness to label omissions.

## Practical use

A reference for studying knowledge removal during pretraining, especially for comparing tradeoffs among label noise, retention of adjacent-domain knowledge, compute cost, and difficulty of recovery via retraining.

## Evidence and limitations

Experiments used at most a 254M-parameter model and relied mainly on loss metrics, without directly testing dangerous-capability benchmarks or MoE architectures; the 7x figure comes from a specific fine-tuning setup and does not equal comprehensive safety. Supplying relevant knowledge at inference time can still bypass parameter-level removal.

[Source](https://alignment.anthropic.com/2025/selective-gradient-masking)
