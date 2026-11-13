---
article_id: fdc10e3226e65f8bbe12
source_content_hash: 7c0fa738837cb85f6f7c356c62b77b155a587af76c58aabb793cd24f3dfa7f83
source_summary_hash: cf46b116e650fe82d71a0348fc97689c583d8a7f62aadfc11f6293c40eb043a0
generated_at: '2026-11-13T10:47:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our method only captures a fraction of the total computation performed
  by Claude
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: c4ff2ee6dd286852ea0bd5513a44cfb71d66578b9dbe4bdf0e3beb6ef4d6d926
---

# Tracing the thoughts of a large language model

The article presents a method linking interpretable features into computational circuits, applied to Claude 3.5 Haiku on simple tasks studying cross-language concept sharing, rhyme planning, multi-step reasoning, hallucinations, and jailbreaks. By tracing and intervening on internal features, researchers observed the model planning parts of its output in advance, and that verbal explanations sometimes do not faithfully reflect internal computation. The authors treat these results as a proof of concept for auditing model mechanisms while acknowledging the method captures only part of the computation and circuit explanations remain labor-intensive.

## Practical use

Offers concrete cases of the gap between output text and internal computation, and a reference for model auditing and mechanistic research, showing how feature interventions can test parts of computational pathways.

## Evidence and limitations

Evidence mainly comes from one specific model and short tasks and cannot be generalized to all models' full thought mechanisms; the tools may produce artifacts and cannot yet reliably explain long complex reasoning or guarantee alignment.

[Source](https://www.anthropic.com/research/tracing-thoughts-language-model)
