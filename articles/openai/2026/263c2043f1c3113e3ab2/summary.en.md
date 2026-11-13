---
article_id: 263c2043f1c3113e3ab2
source_content_hash: 3cc70cf002396429f0515a6eeb30581303ab74c2b68b11e663d9cf2530d30b02
source_summary_hash: ea78cc67230449507843206521af2cd9c00f9607a8cb228fab747c28b1713f33
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The Model Spec is not a claim that our models already behave this way
  perfectly today.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: c381f18af7bf35589b0176d26fd81042f16399867905469e4e0d354551eedea1
---

# Inside our approach to the Model Spec

The article explains the structure and purpose of OpenAI's Model Spec as a public framework for model behavior: instruction hierarchy resolves conflicts, with non-overridable safety rules and adjustable defaults balancing safety, user freedom, and developer control. It serves training, evaluation, internal collaboration, and public oversight, using concrete examples and judgment criteria for ambiguous situations. It also describes supporting situational evaluations and a feedback-based revision mechanism, emphasizing that the Spec describes intended behavior and actual models have not fully reached it.

## Practical use

Helps developers distinguish hard boundaries from overridable defaults, and gives researchers a framework for designing behavioral evaluations, analyzing anomalous outputs, and providing policy feedback.

## Evidence and limitations

This is a statement of behavioral goals and governance process, not a complete training implementation or product-wide safety specification; training lag, coverage gaps, and generalization errors can cause divergence between actual behavior and the spec.

[Source](https://openai.com/index/our-approach-to-the-model-spec)
