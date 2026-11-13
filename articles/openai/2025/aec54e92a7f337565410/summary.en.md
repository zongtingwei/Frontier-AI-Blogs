---
article_id: aec54e92a7f337565410
source_content_hash: e49ba862399908dbe73fd4e2ffaf527ee163aa6fe36dd51bc79c43a674817532
source_summary_hash: 9b4528f8e427c9fe4173bbfc3aa02cc0fd540d1eff8dc68603e74d98ff6642ae
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: safe-completion is a new safety-training approach to maximize model
  helpfulness within safety constraints.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:15+00:00'
  input_hash: 00b43c9b76ab0ae3a65a924199648f031826b76d63cffbc9c84c6ba91abd73b2
---

# From hard refusals to safe-completions: toward output-centric safety training

The article describes GPT-5's safe-completions method, which shifts safety training from deciding whether to comply with or refuse a user's input toward constraining the output itself: unsafe responses are penalized by severity, and helpfulness is rewarded within safe responses. For ambiguous dual-use questions, the model can offer high-level explanations, partial answers, or safe alternatives. The official report says both safety and helpfulness improved in production-model comparisons and controlled experiments, with lower harm severity from erroneous outputs.

## Practical use

It offers a reference for designing training objectives and evaluations for dual-use tasks, allowing simultaneous assessment of whether outputs are safe, whether safe responses are helpful, and how severe mistakes are.

## Evidence and limitations

The article does not present specific figures from charts or full experimental methods; differences between production models cannot be attributed solely to this training method, and helpfulness metrics are limited to safe responses. The results do not mean all dangerous outputs are eliminated.

[Source](https://openai.com/index/gpt-5-safe-completions)
