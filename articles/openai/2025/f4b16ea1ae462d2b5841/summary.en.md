---
article_id: f4b16ea1ae462d2b5841
source_content_hash: 4fbdd6657fb0dbc762d1e81f80801237c18844ded3569aae18e5b3fa273558b0
source_summary_hash: 3f060676c586ac19eea822f687911fcb6b5772cb31a41ce49d1a5bc6e90439e7
generated_at: '2026-11-13T10:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We see that in many cases, this probability decays—often to near zero—as
  the inference-time compute grows
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: a99462ce77f10a239c2dab62db6e1e6920e253de03659a09ef917714df75a716
---

# Trading Inference-Time Compute for Adversarial Robustness

The article reports preliminary experiments showing that giving o1-preview and o1-mini more inference-time compute reduced attack success rates across various math, factual question-answering, image, and safety tasks, sometimes approaching zero. The researchers also tested static and adaptive attacks and found the improvement is not universal: some attack success rates first rise then fall, others do not decline with more compute, and attackers can induce the model to stop or think ineffectively.

## Practical use

A research reference for treating inference budget as a variable in safety evaluation, suggesting attackers' resources, task capability, and actual compute usage should be examined together.

## Evidence and limitations

Findings are preliminary and do not cover all attack-dataset combinations; more compute is not a universal defense, with clear exceptions in settings like StrongREJECT and language-model-program attacks.

[Source](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness)
