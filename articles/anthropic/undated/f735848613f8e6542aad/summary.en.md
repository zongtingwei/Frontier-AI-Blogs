---
article_id: f735848613f8e6542aad
source_content_hash: ee8188bd97aecdccae25a8cf0467ac0f61d628eaf380ec118b626bb8370bc0b6
source_summary_hash: 2f52a749211f9826c4f5e2530f3dc7db20ec8e8387a3be0bda7950cd27e58d7f
generated_at: '2026-11-13T10:51:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We stress that in today’s models, this capacity is highly unreliable
  and context-dependent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:24+00:00'
  input_hash: a5f7388f816587c57f93d5802628a77b06fed4fe8fd52ea71fca23658b9b586c
---

# Emergent Introspective Awareness in Large Language Models

The study injects concept vectors into model activations to test whether self-reports have a causal link to internal states, rather than judging introspection from dialogue alone. Experiments found some models can identify injected concepts, distinguish internal representations from input text, and use prior activations to judge whether a prefilled output came from themselves; Claude Opus 4 and 4.1 performed strongest overall, with injection detection success around 20% at appropriate layers and strengths. Models could also modulate some concept representations on instruction, but these capabilities are highly unreliable and context-dependent.

## Practical use

Offers intervention-experiment and control-design references for studying the trustworthiness of model self-reports, and helps distinguish functional introspection from inferred outputs or unverified experience claims.

## Evidence and limitations

Concept injection is an artificial setup, and results are sensitive to prompts, layer positions, and strengths. Metacognitive representations are not directly proven, cross-model differences have confounds, and the research does not show human-like self-awareness or subjective experience.

[Source](https://transformer-circuits.pub/2025/introspection/index.html)
